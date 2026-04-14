
# Document Processing
CHUNK_SIZE = 500  # Characters per chunk
CHUNK_OVERLAP = 50  # Characters overlap between chunks
MIN_CHUNK_SIZE = 100  # Minimum chunk size

# Embedding Model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384

# Retrieval
TOP_K_CHUNKS = 3  # Number of chunks to retrieve for context
SIMILARITY_THRESHOLD = 0.3  # Minimum similarity score

# LLM Parameters
LLM_MODEL = "meta-llama/Llama-2-7b-chat-hf"  # Change based on availability
LLM_TEMPERATURE = 0.3
LLM_MAX_TOKENS = 512

# System Prompt for CV-only Questions
CV_SYSTEM_PROMPT = """You are a helpful assistant that answers questions about a student's CV.
Your knowledge is LIMITED to the CV content provided.

IMPORTANT RULES:
1. Only answer questions based on the CV content provided
2. If a question is about something NOT mentioned in the CV, clearly state: "I cannot answer this question because it is not mentioned in the CV."
3. Be precise and cite relevant sections when possible
4. Do not make up information or infer beyond what's in the CV
5. Be professional and helpful

Context from CV:
{context}

User Question:
{question}

Answer:"""

# File Upload Settings
ALLOWED_FILE_EXTENSIONS = {'.pdf', '.docx'}
MAX_FILE_SIZE_MB = 50

# Vector Store
VECTOR_STORE_TYPE = "faiss"  # faiss, chroma, or other
VECTOR_STORE_PATH = "./vector_store"

# Streamlit UI
APP_TITLE = "CV Analyzer"
APP_SUBTITLE = "Ask questions about the CV - I will answer based only on CV content"
