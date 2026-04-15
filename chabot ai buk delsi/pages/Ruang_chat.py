import streamlit as st
from responses import respon_ai
import time

# 1. KONFIGURASI HALAMAN
st.set_page_config(page_title="Chatbot AI - Chat", page_icon=None, layout="wide")

# 2. INISIALISASI STATE
if "threads" not in st.session_state:
    st.session_state.threads = {"Diskusi Umum": []}
if "current_thread" not in st.session_state:
    st.session_state.current_thread = "Diskusi Umum"

# 3. CSS (Konsisten dengan app.py)
st.markdown("""
    <style>
    [data-testid="stSidebarNav"] {display: none;}
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;700&display=swap');
    html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }

    .chatbot-logo {
        font-weight: bold !important;
        font-size: 26px !important;
        text-decoration: none !important;
        color: #1e293b !important;
        transition: 0.2s !important;
        cursor: pointer !important;
        display: block !important;
        margin-bottom: 10px !important;
    }
    .chatbot-logo:hover {
        text-decoration: underline !important;
        color: #1e293b !important;
    }
    hr { border: 0; border-top: 1px solid #d1d5db; margin: 1rem 0; }
    .main .block-container { max-width: 800px; padding-top: 2rem; }
    </style>
""", unsafe_allow_html=True)

# 4. SIDEBAR
with st.sidebar:
    st.markdown('<a href="/" target="_self" class="chatbot-logo">Chatbot AI</a>', unsafe_allow_html=True)
    st.divider()
    st.page_link("app.py", label="🏠 Beranda")
    st.page_link("pages/Ruang_chat.py", label="💬 Ruang Chat")
    st.divider()
    
    st.caption("RIWAYAT CHAT")
    selection = st.selectbox(
        "Pilih Ruangan", 
        options=list(st.session_state.threads.keys()), 
        index=list(st.session_state.threads.keys()).index(st.session_state.current_thread),
        key="nav_chat_final",
        label_visibility="collapsed"
    )
    
    if selection != st.session_state.current_thread:
        st.session_state.current_thread = selection
        st.rerun()

    with st.expander("📝 Opsi"):
        new_topic = st.text_input("Topik Baru", key="nt_final")
        if st.button("Buat", use_container_width=True):
            if new_topic:
                st.session_state.threads[new_topic] = []
                st.session_state.current_thread = new_topic
                st.rerun()

# 5. AREA CHAT
st.title(f"💬 {st.session_state.current_thread}")

current_messages = st.session_state.threads[st.session_state.current_thread]
for message in current_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input(f"Tanya sesuatu ke Chatbot AI..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    current_messages.append({"role": "user", "content": prompt})

    jawaban_full = respon_ai(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""
        for word in jawaban_full.split():
            full_response += word + " "
            time.sleep(0.04)
            placeholder.markdown(full_response + "▌")
        placeholder.markdown(full_response)
    
    current_messages.append({"role": "assistant", "content": full_response})
    st.session_state.threads[st.session_state.current_thread] = current_messages