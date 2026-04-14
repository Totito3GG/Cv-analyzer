import streamlit as st
import os
from pathlib import Path

from src.rag_pipeline import run_rag_pipeline, process_question
from src.config import ALLOWED_FILE_EXTENSIONS


def init_session_state():
    if 'vector_store' not in st.session_state:
        st.session_state.vector_store = None
    if 'current_cv' not in st.session_state:
        st.session_state.current_cv = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []


def handle_cv_upload(uploaded_file):
    if uploaded_file is None:
        return
    
    file_extension = Path(uploaded_file.name).suffix.lower()
    if file_extension not in ALLOWED_FILE_EXTENSIONS:
        st.error(f"❌ Unsupported file type. Allowed: {', '.join(ALLOWED_FILE_EXTENSIONS)}")
        return
    
    temp_path = f"temp_{uploaded_file.name}"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    try:
        with st.spinner("🔄 Analyzing your CV..."):
            vector_store = run_rag_pipeline(temp_path)
            st.session_state.vector_store = vector_store
            st.session_state.current_cv = uploaded_file.name
            st.session_state.chat_history = []
        st.success(f"✅ CV loaded: {uploaded_file.name}")
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


def handle_chat_message(question: str):
    # Add user message
    st.session_state.chat_history.append({
        'role': 'user',
        'content': question
    })
    
    # Get AI response
    with st.spinner("⏳"):
        success, answer = process_question(question, st.session_state.vector_store)
    
    # Add assistant message
    st.session_state.chat_history.append({
        'role': 'assistant',
        'content': answer if success else f"❌ {answer}"
    })


def reset_cv_state():
    st.session_state.vector_store = None
    st.session_state.current_cv = None
    st.session_state.chat_history = []


def clear_chat_history():
    st.session_state.chat_history = []
