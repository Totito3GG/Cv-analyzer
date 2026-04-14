# Copilot Instructions for RAG Chatbot Project

## Project Overview
This is a Retrieval-Augmented Generation (RAG) Chatbot system built with Streamlit. The application enables users to upload CV files (PDF or DOCX) and ask questions that are answered exclusively based on the CV content.

## Project Structure
- `app.py` - Main Streamlit application (Step 11: Interface)
- `src/rag_pipeline.py` - All RAG pipeline functions (Steps 1-10)
- `src/config.py` - Configuration constants
- `src/__init__.py` - Package exports
- `requirements.txt` - Python dependencies
- `README.md` - Project documentation

## RAG Pipeline Overview (11 Steps)
1. **load_cv()** - Extract text from PDF/DOCX
2. **clean_text()** - Normalize and preprocess text
3. **chunk_document()** - Split into overlapping segments
4. **build_embeddings()** - Convert chunks to vectors
5. **create_vector_store()** - Create FAISS index
6. **retrieve_relevant_chunks()** - Find k most similar chunks
7. **build_prompt()** - Construct LLM instruction
8. **generate_answer()** - Produce LLM response
9. **answer_cv_only()** - Security check for CV-only questions
10. **reload_vector_store()** - Handle new CV uploads
11. **run_streamlit_app()** - User interface

## Setup Instructions

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run the Application
```bash
cd C:\Users\mosta\chatbot_rag
streamlit run app.py
```

## Key Features
- ✅ Upload PDF or DOCX CV files
- ✅ Automatic vector store creation and indexing
- ✅ CV-only question enforcement with security checks
- ✅ Real-time chat interface with history
- ✅ Automatic history reset on CV change
- ✅ Display current loaded CV

## Technology Stack
- **Streamlit** - Web UI framework
- **LangChain** - RAG orchestration
- **Sentence Transformers** - Embedding model (all-MiniLM-L6-v2)
- **FAISS** - Vector database
- **PyPDF2 & python-docx** - Document parsing

## Configuration
Edit `src/config.py` to modify:
- Chunk size and overlap
- Embedding model
- Number of retrieved chunks (TOP_K_CHUNKS)
- Similarity threshold
- File size limits

## Important Notes
- Each function is modular and independently testable
- The vector store is completely cleared on new CV upload (no mixing)
- The chatbot refuses to answer off-topic questions
- Chat history automatically resets when a new CV is loaded
- LLM integration is a placeholder - configure your LLM provider

## Next Steps
1. Install dependencies
2. Configure LLM provider in `generate_answer()` function
3. Test with sample CV
4. Deploy with appropriate hosting platform
