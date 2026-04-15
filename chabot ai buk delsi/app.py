import streamlit as st

# 1. KONFIGURASI HALAMAN
st.set_page_config(page_title="Chatbot AI", page_icon=None, layout="wide")

# 2. INISIALISASI STATE
if "threads" not in st.session_state:
    st.session_state.threads = {"Diskusi Umum": []}

# 3. CSS GLOBAL (Minimalis & Anti-Biru)
st.markdown("""
    <style>
    [data-testid="stSidebarNav"] {display: none;}
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;700&display=swap');
    html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }

    /* Gaya Logo Chatbot (Hitam, Bold, Clickable) */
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

    .option-card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        text-align: center;
        min-height: 150px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    </style>
""", unsafe_allow_html=True)

# 4. SIDEBAR
with st.sidebar:
    st.markdown('<a href="/" target="_self" class="chatbot-logo">Chatbot AI</a>', unsafe_allow_html=True)
    st.divider()
    st.page_link("app.py", label="🏠 Beranda")
    st.page_link("pages/Ruang_chat.py", label="💬 Ruang Chat")
    st.divider()

# 5. KONTEN UTAMA
st.markdown("""
    <div style="background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); padding: 80px 40px; border-radius: 24px; color: white; text-align: center;">
        <h1 style='font-size: 50px; margin-bottom: 10px;'>Selamat Datang di Chatbot AI</h1>
        <p style='font-size: 18px; opacity: 0.8;'>Pilih modul pembelajaran di bawah ini untuk memulai.</p>
    </div>
""", unsafe_allow_html=True)

st.write("##")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="option-card"><h3>💬 Ruang Chat</h3><p>Diskusi interaktif dengan AI tentang materi kuliah.</p></div>', unsafe_allow_html=True)
    if st.button("Masuk Chat", use_container_width=True, key="btn_chat"):
        st.switch_page("pages/Ruang_chat.py")
with col2:
    st.markdown('<div class="option-card"><h3>📝 Latihan AI</h3><p>Uji pemahamanmu dengan kuis mingguan.</p></div>', unsafe_allow_html=True)
    if st.button("Mulai Latihan", use_container_width=True, key="btn_quiz"):
        st.info("Fitur kuis sedang dipersiapkan!") 
with col3:
    st.markdown('<div class="option-card"><h3>📖 Materi AI</h3><p>Lihat ringkasan materi dan glosarium.</p></div>', unsafe_allow_html=True)
    if st.button("Lihat Materi", use_container_width=True, key="btn_materi"):
        st.info("Halaman materi akan segera hadir.")