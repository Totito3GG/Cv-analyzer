import streamlit as st


def setup_page_config():
    st.set_page_config(
        page_title="CV Analyzer",
        page_icon="📄",
        layout="centered",
        initial_sidebar_state="collapsed"
    )


def setup_custom_css():
    st.markdown("""
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background: linear-gradient(180deg, #0f141a 0%, #111318 100%);
            color: #ececf1;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
        }
        
        .main {
            background: transparent;
            padding: 40px 16px !important;
        }
        
        .main-title {
            font-size: 56px;
            font-weight: 800;
            color: #fff;
            margin: 40px 0 32px;
            line-height: 1.2;
            letter-spacing: -1px;
            text-align: center;
        }
        
        .subtitle {
            font-size: 15px;
            color: #8b949e;
            margin-bottom: 40px;
            max-width: 640px;
            margin-left: auto;
            margin-right: auto;
            line-height: 1.6;
            display: none;
        }
        
        /* Upload Zone */
        .upload-zone {
            max-width: 750px;
            margin: 32px auto;
            background: rgba(13, 17, 23, 0.5);
            border: 2px dashed rgba(88, 166, 255, 0.25);
            border-radius: 12px;
            padding: 56px 32px;
            text-align: center;
            transition: all 0.3s ease;
        }
        
        .upload-zone:hover {
            border-color: rgba(88, 166, 255, 0.6);
            background: rgba(13, 17, 23, 0.8);
            cursor: pointer;
        }
        
        .upload-icon {
            font-size: 48px;
            margin-bottom: 16px;
        }
        
        .upload-text {
            font-size: 15px;
            color: #fff;
            font-weight: 600;
            margin-bottom: 6px;
        }
        
        .upload-hint {
            font-size: 12px;
            color: #8b949e;
        }
        
        /* File display */
        .file-display {
            max-width: 800px;
            margin: 40px auto;
            background: rgba(13, 17, 23, 0.8);
            border: 1px solid rgba(88, 166, 255, 0.2);
            border-radius: 12px;
            padding: 16px 20px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        
        .file-info {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        
        .file-name {
            font-size: 14px;
            color: #58a6ff;
            font-weight: 500;
        }
        
        .file-size {
            font-size: 12px;
            color: #8b949e;
        }
        
        /* Buttons */
        .stButton > button {
            background: linear-gradient(135deg, #58a6ff 0%, #79c0ff 100%) !important;
            color: #0d1117 !important;
            border: none !important;
            border-radius: 6px !important;
            padding: 10px 20px !important;
            font-weight: 600 !important;
            font-size: 14px !important;
            cursor: pointer !important;
            transition: all 0.2s ease !important;
            box-shadow: 0 4px 12px rgba(88, 166, 255, 0.2) !important;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 8px 20px rgba(88, 166, 255, 0.3) !important;
        }
        
        /* Chat Container */
        .chat-section {
            max-width: 900px;
            margin: 40px auto;
        }
        
        .chat-box {
            background: rgba(13, 17, 23, 0.8);
            border: 1px solid rgba(88, 166, 255, 0.15);
            border-radius: 12px;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            height: 500px;
        }
        
        .chat-header {
            background: rgba(13, 17, 23, 0.6);
            border-bottom: 1px solid rgba(88, 166, 255, 0.1);
            padding: 16px 20px;
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 14px;
            font-weight: 600;
            color: #58a6ff;
        }
        
        .status-dot {
            width: 8px;
            height: 8px;
            background: #3fb950;
            border-radius: 50%;
            display: inline-block;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        .chat-messages {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }
        
        .message {
            display: flex;
            gap: 12px;
            animation: slideIn 0.3s ease;
        }
        
        .message.user {
            justify-content: flex-end;
        }
        
        .message-content {
            max-width: 70%;
            padding: 12px 16px;
            border-radius: 8px;
            font-size: 14px;
            line-height: 1.5;
        }
        
        .message.assistant .message-content {
            background: rgba(88, 166, 255, 0.1);
            border-left: 3px solid #58a6ff;
            color: #e6edf3;
        }
        
        .message.user .message-content {
            background: #238636;
            color: #fff;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .chat-input-area {
            background: rgba(13, 17, 23, 0.4);
            border-top: 1px solid rgba(88, 166, 255, 0.1);
            padding: 16px 20px;
            display: flex;
            gap: 8px;
        }
        
        .stTextInput input {
            background: rgba(13, 17, 23, 0.8) !important;
            border: 1px solid rgba(88, 166, 255, 0.2) !important;
            color: #e6edf3 !important;
            border-radius: 6px !important;
            padding: 10px 14px !important;
            font-size: 14px !important;
        }
        
        .stTextInput input:focus {
            border-color: #58a6ff !important;
            box-shadow: 0 0 0 3px rgba(88, 166, 255, 0.1) !important;
        }
        
        /* Input placeholder */
        .stTextInput input::placeholder {
            color: #6e7681 !important;
        }
        
        /* Hide streamlit elements */
        #MainMenu { visibility: hidden; }
        footer { display: none; }
        .stStatusBar { visibility: hidden; }
        
        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(13, 17, 23, 0.3);
        }
        
        ::-webkit-scrollbar-thumb {
            background: rgba(88, 166, 255, 0.2);
            border-radius: 3px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: rgba(88, 166, 255, 0.4);
        }
    </style>
    """, unsafe_allow_html=True)


def render_landing_page(ALLOWED_FILE_EXTENSIONS):
    st.markdown("""
    <h1 class="main-title">Analyze your CV with <span style="background: linear-gradient(135deg, #58a6ff, #79c0ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">AI</span></h1>
    """, unsafe_allow_html=True)
    
    st.markdown("""<p style="text-align: center; color: #8b949e; font-size: 16px; margin-bottom: 20px;">📄 Upload your CV (PDF, DOCX)</p>""", unsafe_allow_html=True)
    
    st.markdown("""
    <div class="upload-zone">
        <div class="upload-icon">⬆️</div>
        <div class="upload-text">Drop your CV here</div>
        <div class="upload-hint">PDF or DOCX — Max 100MB</div>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Drag and drop your CV here",
        type=list(ext.lstrip('.') for ext in ALLOWED_FILE_EXTENSIONS),
        label_visibility="collapsed"
    )
    
    if uploaded_file:
        st.markdown(f"""
        <div class="file-display">
            <div class="file-info">
                <div>📄</div>
                <div>
                    <div class="file-name">{uploaded_file.name}</div>
                    <div class="file-size">{(uploaded_file.size/1024):.1f} KB</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    return uploaded_file


def render_chat_history():
    chat_html = """
    <div class="chat-section">
        <div class="chat-box">
            <div class="chat-header">
                🤖 CV Assistant <span class="status-dot"></span>
            </div>
            <div class="chat-messages">
    """
    
    # Add all messages to HTML
    if st.session_state.chat_history:
        for msg in st.session_state.chat_history:
            role = msg['role']
            content = msg['content']
            msg_class = "user" if role == "user" else "assistant"
            chat_html += f"""        <div class="message {msg_class}">
            <div class="message-content">{content}</div>
        </div>
    """
    else:
        chat_html += """        <div class="message assistant">
            <div class="message-content">Hello! How can I help you with the CV today?</div>
        </div>
    """
    
    chat_html += """            </div>
        </div>
    </div>
    """
    
    st.markdown(chat_html, unsafe_allow_html=True)


def render_chat_input():
    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    
    with st.form(key="chat_form", clear_on_submit=True):
        col1, col2 = st.columns([1, 0.12])
        with col1:
            question = st.text_input(
                "",
                placeholder="Ask about your CV...",
                label_visibility="collapsed"
            )
        with col2:
            submit = st.form_submit_button("⏎", help="Send")
    
    return submit, question


def render_control_buttons():
    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        change_cv = st.button("📤 Change CV", use_container_width=True)
    with col2:
        clear_chat = st.button("🗑️ Clear Chat", use_container_width=True)
    
    return change_cv, clear_chat


def render_chat_page():
    st.markdown(f"<h1 class='main-title'>Chat with your CV</h1>", unsafe_allow_html=True)
    
    # Render chat history
    render_chat_history()
    
    # Render input
    submit, question = render_chat_input()
    
    # Render control buttons
    change_cv, clear_chat = render_control_buttons()
    
    return submit, question, change_cv, clear_chat
