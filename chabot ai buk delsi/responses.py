import json
import os
import difflib
import re
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_JSON = os.path.join(BASE_DIR, "data", "materi_ai.json")

def load_materi():
    try:
        if not os.path.exists(FILE_JSON):
            return []
        with open(FILE_JSON, "r", encoding="utf-8") as file:
            data = json.load(file)
        return [item for item in data if isinstance(item, dict) and "pertanyaan" in item]
    except Exception:
        return []

def bersihkan_teks(teks):
    teks = teks.lower().strip()
    # Anti-Typo: Menghapus karakter berulang (haloooo -> haloo)
    teks = re.sub(r'(.)\1+', r'\1\1', teks)
    # Hapus tanda baca
    teks = re.sub(r"[^\w\s]", "", teks)
    return re.sub(r"\s+", " ", teks)

def hitung_skor_kata(input_user, pertanyaan_data):
    kata_user = set(input_user.split())
    kata_data = set(pertanyaan_data.split())
    if not kata_user or not kata_data: return 0
    return len(kata_user.intersection(kata_data)) / len(kata_data)

def cari_jawaban(pertanyaan_user, data_materi):
    if not data_materi:
        return "Maaf, data materi belum tersedia."

    user_clean = bersihkan_teks(pertanyaan_user)
    daftar_p_clean = [bersihkan_teks(item["pertanyaan"]) for item in data_materi]

    # 1. Cek kecocokan persis
    for item in data_materi:
        if bersihkan_teks(item["pertanyaan"]) == user_clean:
            return item["jawaban"]

    # 2. Cek kemiripan teks (Fuzzy Matching)
    cocok = difflib.get_close_matches(user_clean, daftar_p_clean, n=1, cutoff=0.4)
    if cocok:
        for item in data_materi:
            if bersihkan_teks(item["pertanyaan"]) == cocok[0]:
                return item["jawaban"]

    # 3. Cek Skor Kata Kunci
    skor_terbaik = 0
    jawaban_terbaik = None
    for item in data_materi:
        skor = hitung_skor_kata(user_clean, bersihkan_teks(item["pertanyaan"]))
        if skor > skor_terbaik:
            skor_terbaik = skor
            jawaban_terbaik = item["jawaban"]

    if skor_terbaik >= 0.3:
        return jawaban_terbaik

    return None # Berikan None agar bisa diproses di respon_ai

def respon_ai(pertanyaan_user):
    user_input = bersihkan_teks(pertanyaan_user)
    kata_kunci_user = user_input.split()
    
    # --- 1. LOGIKA SAPAAN (GREETING) ---
    sapaan_halo = ["halo", "hi", "hai", "hey", "hallo", "pagi", "siang", "malam", "p"]
    if any(kata in kata_kunci_user for kata in sapaan_halo):
        return random.choice([
            "Halo! Senang bertemu denganmu. Apa yang ingin kamu pelajari tentang AI hari ini?",
            "Hai! Saya asisten belajarmu. Ada materi AI yang membingungkan?",
            "Halo juga! Mari kita eksplorasi dunia AI bersama."
        ])

    # --- 2. LOGIKA CHIT-CHAT (BASA-BASI) ---
    # Tambahkan deteksi pertanyaan personal di sini
    if any(k in user_input for k in ["kabar", "apa kabar", "how are you", "gimana"]):
        return "Kabar saya sangat baik dan penuh energi untuk membantumu belajar AI! Kamu sendiri bagaimana?"
    
    if any(k in user_input for k in ["siapa", "namamu", "identitas"]):
        return "Saya adalah AI Learning Assistant yang dirancang untuk menemanimu menguasai materi Artificial Intelligence. Panggil saja saya AI-Bot!"

    # --- 3. LOGIKA MATERI (JSON) ---
    data_materi = load_materi()
    jawaban = cari_jawaban(pertanyaan_user, data_materi)
    
    if jawaban:
        pembuka = ["Wah, pertanyaan bagus! ", "Menarik sekali. Jadi begini, ", "Tentu, saya jelaskan ya. "]
        return f"{random.choice(pembuka)}{jawaban}"
    
    # --- 4. RESPON DEFAULT ---
    return "Maaf ya, saya belum punya data soal itu. Mungkin kamu bisa tanya tentang jenis-jenis AI atau contoh penerapannya?"