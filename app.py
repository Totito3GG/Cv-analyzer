import streamlit as st
import sys
import os
from dotenv import load_dotenv

load_dotenv()

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.ui import setup_page_config, setup_custom_css, render_landing_page, render_chat_page
from src.app_logic import init_session_state, handle_cv_upload, handle_chat_message, reset_cv_state, clear_chat_history
from src.config import ALLOWED_FILE_EXTENSIONS

setup_page_config()
setup_custom_css()
init_session_state()

if st.session_state.vector_store is None:
    uploaded_file = render_landing_page(ALLOWED_FILE_EXTENSIONS)
    
    if uploaded_file:
        if st.button("📤 Load CV", use_container_width=False):
            handle_cv_upload(uploaded_file)
            st.rerun()

else:
    submit, question, change_cv, clear_chat = render_chat_page()
    
    if submit and question:
        handle_chat_message(question)
        st.rerun()
    
    if change_cv:
        reset_cv_state()
        st.rerun()
    
    if clear_chat:
        clear_chat_history()
        st.rerun()

