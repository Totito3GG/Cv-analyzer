# RAG Chatbot - CV Question Answering System

A modular Retrieval-Augmented Generation (RAG) chatbot built with Streamlit that answers questions exclusively about a student's CV.

## Project Structure

```
chatbot_rag/
├── src/
│   ├── rag_pipeline.py      # All RAG pipeline functions
│   ├── config.py            # Configuration and constants
│   └── utils.py             # Utility functions
├── app.py                   # Streamlit application
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── reports/                # Technical report directory
```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
streamlit run app.py
```

## Pipeline Overview

The application implements a complete RAG pipeline with these steps:

1. **Load CV** - Extract text from PDF/DOCX files
2. **Clean Text** - Preprocess and normalize text
3. **Chunk Document** - Split into manageable segments
4. **Build Embeddings** - Convert chunks to vectors
5. **Create Vector Store** - Index vectors for fast retrieval
6. **Retrieve Chunks** - Find relevant context
7. **Build Prompt** - Construct LLM instruction
8. **Generate Answer** - Produce response from LLM
9. **Security Check** - Refuse off-topic questions
10. **Reload Vector Store** - Handle new CV uploads
11. **Streamlit Interface** - User interaction layer

## Features

- ✅ Upload PDF or DOCX CV files
- ✅ Automatic vector store creation
- ✅ CV-only question enforcement
- ✅ Chat history tracking
- ✅ Automatic history reset on CV change
- ✅ Display current loaded CV

## Technology Stack

- **Streamlit** - Web interface
- **LangChain** - RAG orchestration
- **Sentence Transformers** - Embeddings
- **FAISS** - Vector store
- **PyPDF/python-docx** - Document parsing

## Usage

1. Start the application
2. Upload a CV (PDF or DOCX format)
3. Ask questions about the CV content
4. Chatbot responds with CV-relevant information only

## Development Notes

Each function is modular and can be tested independently. The pipeline is designed to be extensible and easy to modify.
