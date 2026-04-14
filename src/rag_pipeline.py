"""
RAG Pipeline Implementation
Each step of the RAG pipeline is implemented as a separate, modular function.
"""

import os
from pathlib import Path
from typing import List, Tuple
import re
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from pypdf import PdfReader
from docx import Document
from sentence_transformers import SentenceTransformer
from langchain.schema import Document as LangChainDocument
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
import shutil

from config import (
    CHUNK_SIZE, CHUNK_OVERLAP, EMBEDDING_MODEL, TOP_K_CHUNKS,
    SIMILARITY_THRESHOLD, CV_SYSTEM_PROMPT, VECTOR_STORE_PATH
)


# ============================================================================
# STEP 1: LOAD CV - Read file and extract raw text
# ============================================================================

def load_cv(file_path: str) -> str:
    """
    Load CV from PDF or DOCX file and extract raw text.
    
    Args:
        file_path (str): Path to the PDF or DOCX file
        
    Returns:
        str: Extracted text from the CV
        
    Raises:
        ValueError: If file type is not supported
        FileNotFoundError: If file doesn't exist
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    file_extension = Path(file_path).suffix.lower()
    
    if file_extension == '.pdf':
        return _load_pdf(file_path)
    elif file_extension == '.docx':
        return _load_docx(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_extension}")


def _load_pdf(file_path: str) -> str:
    """
    Extract text from a PDF file.
    
    Args:
        file_path (str): Path to PDF file
    
    Returns:
        str: Extracted text
    """
    text = ""
    try:
        pdf_reader = PdfReader(file_path)
        for page in pdf_reader.pages:
            text += page.extract_text()
    except Exception as e:
        raise ValueError(f"Error reading PDF: {str(e)}")
    
    return text


def _load_docx(file_path: str) -> str:
    """
    Extract text from a DOCX file.
    
    Args:
        file_path (str): Path to DOCX file
        
    Returns:
        str: Extracted text
    """
    text = ""
    try:
        doc = Document(file_path)
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
    except Exception as e:
        raise ValueError(f"Error reading DOCX: {str(e)}")
    
    return text


# ============================================================================
# STEP 2: CLEAN TEXT - Preprocess and normalize text
# ============================================================================

def clean_text(text: str) -> str:
    """
    Clean and normalize text by removing noise and excess whitespace.
    
    Args:
        text (str): Raw text to clean
        
    Returns:
        str: Cleaned text
    """
    # Remove multiple consecutive spaces
    text = re.sub(r' +', ' ', text)
    
    # Remove multiple line breaks
    text = re.sub(r'\n\n+', '\n', text)
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    # Remove common PDF artifacts and special characters
    text = re.sub(r'[^\w\s\n\-\.\,\(\)\:]', '', text)
    
    # Normalize line breaks
    text = text.replace('\r\n', '\n')
    
    return text


# ============================================================================
# STEP 3: CHUNK DOCUMENT - Split text into manageable segments
# ============================================================================

def chunk_document(text: str, chunk_size: int = CHUNK_SIZE, 
                   overlap: int = CHUNK_OVERLAP) -> List[str]:
    """
    Split the document into overlapping chunks for processing.
    
    Args:
        text (str): Text to chunk
        chunk_size (int): Size of each chunk in characters
        overlap (int): Overlap between chunks in characters
        
    Returns:
        List[str]: List of text chunks
    """
    chunks = []
    step = chunk_size - overlap
    
    for i in range(0, len(text), step):
        chunk = text[i:i + chunk_size]
        if len(chunk) > 0:
            chunks.append(chunk.strip())
    
    return chunks


# ============================================================================
# STEP 4: BUILD EMBEDDINGS - Convert text chunks to numerical vectors
# ============================================================================

def build_embeddings(chunks: List[str], model_name: str = EMBEDDING_MODEL) -> List[List[float]]:
    """
    Convert text chunks into embedding vectors.
    
    Args:
        chunks (List[str]): List of text chunks
        model_name (str): Name of the embedding model to use
        
    Returns:
        List[List[float]]: List of embedding vectors
    """
    try:
        model = SentenceTransformer(model_name)
        embeddings = model.encode(chunks, show_progress_bar=False)
        return embeddings.tolist()
    except Exception as e:
        raise ValueError(f"Error creating embeddings: {str(e)}")


# ============================================================================
# STEP 5: CREATE VECTOR STORE - Store vectors in a database for fast retrieval
# ============================================================================

def create_vector_store(chunks: List[str], model_name: str = EMBEDDING_MODEL) -> FAISS:
    """
    Create a FAISS vector store from document chunks.
    
    Args:
        chunks (List[str]): List of text chunks
        model_name (str): Name of the embedding model
        
    Returns:
        FAISS: Vector store ready for querying
    """
    # Create LangChain documents
    documents = [LangChainDocument(page_content=chunk) for chunk in chunks]
    
    # Create embeddings
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    
    # Create FAISS vector store
    try:
        vector_store = FAISS.from_documents(documents, embeddings)
        return vector_store
    except Exception as e:
        raise ValueError(f"Error creating vector store: {str(e)}")


# ============================================================================
# STEP 6: RETRIEVE RELEVANT CHUNKS - Find k most similar chunks
# ============================================================================

def retrieve_relevant_chunks(question: str, vector_store: FAISS, 
                            k: int = TOP_K_CHUNKS) -> Tuple[List[str], List[float]]:
    """
    Retrieve the most relevant chunks from the vector store.
    
    Args:
        question (str): User question
        vector_store (FAISS): Vector store to search
        k (int): Number of chunks to retrieve
        
    Returns:
        Tuple[List[str], List[float]]: Chunks and their similarity scores
    """
    try:
        # Search for similar documents
        results = vector_store.similarity_search_with_score(question, k=k)
        
        chunks = []
        scores = []
        
        for doc, score in results:
            chunks.append(doc.page_content)
            scores.append(score)
        
        return chunks, scores
    except Exception as e:
        raise ValueError(f"Error retrieving chunks: {str(e)}")


# ============================================================================
# STEP 7: BUILD PROMPT - Construct the instruction for the LLM
# ============================================================================

def build_prompt(question: str, context_chunks: List[str]) -> str:
    """
    Build the complete prompt to send to the LLM.
    
    Args:
        question (str): User's question
        context_chunks (List[str]): Retrieved relevant chunks
        
    Returns:
        str: Complete prompt for the LLM
    """
    # Combine context chunks
    context = "\n\n".join(context_chunks)
    
    # Build the full prompt using the system prompt template
    prompt = CV_SYSTEM_PROMPT.format(context=context, question=question)
    
    return prompt


# ============================================================================
# STEP 8: GENERATE ANSWER - Produce response from LLM
# ============================================================================

def generate_answer(prompt: str) -> str:
    """
    Generate an answer using Google Gemini API.
    
    Args:
        prompt (str): Complete prompt with context and question
        
    Returns:
        str: Generated answer
        
    Note:
        Requires GOOGLE_API_KEY environment variable to be set.
    """
    try:
        import google.generativeai as genai
        
        # Get API key from environment
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return "❌ Error: GOOGLE_API_KEY environment variable not set. Please configure your Gemini API key."
        
        # Configure the API
        genai.configure(api_key=api_key)
        
        # List available models
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        
        if not available_models:
            return "❌ Error: No models available for generateContent. Check your API key."
        
        # Use the first available model
        model_name = available_models[0]
        
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        
        return response.text
        
    except ImportError:
        return "❌ Error: google-generativeai package not installed. Run: pip install google-generativeai"
    except Exception as e:
        return f"❌ Error generating answer: {str(e)}"


# ============================================================================
# STEP 9: SECURITY CHECK - Refuse off-topic questions
# ============================================================================

def answer_cv_only(question: str, vector_store: FAISS, 
                   threshold: float = SIMILARITY_THRESHOLD) -> Tuple[bool, str]:
    """
    Check if the question is related to the CV content.
    
    Args:
        question (str): User's question
        vector_store (FAISS): Vector store for similarity checking
        threshold (float): Minimum similarity threshold (0-1)
        
    Returns:
        Tuple[bool, str]: (is_cv_related, reason)
            - True if question is about CV content
            - False if question is off-topic
    """
    try:
        # CV-related keywords
        cv_keywords = ['cv', 'resume', 'experience', 'skill', 'education', 'work', 'job', 
                      'qualification', 'background', 'career', 'ability', 'expertise',
                      'project', 'achievement', 'certification', 'language', 'profile']
        
        question_lower = question.lower()
        
        # If question mentions CV-related keywords, allow it
        if any(keyword in question_lower for keyword in cv_keywords):
            return True, "Question is CV-related"
        
        # Otherwise, check similarity
        chunks, scores = retrieve_relevant_chunks(question, vector_store, k=1)
        
        if not scores or scores[0] < threshold:
            return False, "I can only answer questions about the CV or resume content."
        
        return True, "Question is CV-related"
        
    except Exception as e:
        return False, f"Error checking question relevance: {str(e)}"


# ============================================================================
# STEP 10: RELOAD VECTOR STORE - Handle new CV uploads
# ============================================================================

def reload_vector_store(new_cv_path: str) -> FAISS:
    """
    Clear existing vector store and create a new one from a new CV.
    
    Args:
        new_cv_path (str): Path to the new CV file
        
    Returns:
        FAISS: New vector store
    """
    try:
        # Clear old vector store if it exists
        if os.path.exists(VECTOR_STORE_PATH):
            shutil.rmtree(VECTOR_STORE_PATH)
        
        # Load new CV
        raw_text = load_cv(new_cv_path)
        
        # Process through pipeline
        cleaned_text = clean_text(raw_text)
        chunks = chunk_document(cleaned_text)
        vector_store = create_vector_store(chunks)
        
        return vector_store
        
    except Exception as e:
        raise ValueError(f"Error reloading vector store: {str(e)}")


# ============================================================================
# PIPELINE ORCHESTRATION - Complete RAG pipeline
# ============================================================================

def run_rag_pipeline(cv_path: str) -> FAISS:
    """
    Run the complete RAG pipeline on a CV file.
    
    Args:
        cv_path (str): Path to CV file
        
    Returns:
        FAISS: Ready-to-use vector store
    """
    # Step 1: Load CV
    raw_text = load_cv(cv_path)
    
    # Step 2: Clean text
    cleaned_text = clean_text(raw_text)
    
    # Step 3: Chunk document
    chunks = chunk_document(cleaned_text)
    
    # Step 5: Create vector store (includes embedding)
    vector_store = create_vector_store(chunks)
    
    return vector_store


def process_question(question: str, vector_store: FAISS) -> Tuple[bool, str]:
    """
    Process a user question through the RAG pipeline.
    
    Args:
        question (str): User's question
        vector_store (FAISS): Vector store with CV content
        
    Returns:
        Tuple[bool, str]: (success, answer or error message)
    """
    # Step 9: Check if question is CV-related
    is_relevant, security_msg = answer_cv_only(question, vector_store)
    
    if not is_relevant:
        return False, security_msg
    
    # Step 6: Retrieve relevant chunks
    chunks, scores = retrieve_relevant_chunks(question, vector_store)
    
    # Step 7: Build prompt
    prompt = build_prompt(question, chunks)
    
    # Step 8: Generate answer
    answer = generate_answer(prompt)
    
    return True, answer
