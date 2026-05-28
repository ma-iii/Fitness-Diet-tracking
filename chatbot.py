import streamlit as st
import os
from pathlib import Path
from google import genai

# ==========================================
# 1. SETUP API & INSTRUKSI AI
# ==========================================
st.set_page_config(page_title="Chatbot AI")
st.title("⚡ DISCIPLINE: Fitness & Diet Tracker")
# ==========================================
# ULTRA PREMIUM SPORTY CSS CUSTOMIZATION
# ==========================================
st.markdown(
    """
    <style>
    /* 1. Mengubah Background Utama Aplikasi (Smooth Dark Charcoal) */
    .stApp {
        background-color: #0d0f12 !important; 
        color: #e3e6e8 !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* 2. Mengubah Sidebar (Super Clean Minimalist) */
    [data-testid="stSidebar"] {
        background-color: #13171c !important; 
        border-right: 1px solid #1f242d;
    }
    
    /* 3. Mempercantik Teks Menu Sidebar */
    [data-testid="stSidebarNav"] span {
        color: #e3e6e8 !important;
        font-weight: 600 !important;
    }
    
    /* 4. Efek Glowing pada Judul Utama */
    h1 {
        color: #00ffa3 !important; /* Hijau Neo-Mint */
        font-weight: 800 !important;
        letter-spacing: -1.5px;
        text-shadow: 0px 0px 25px rgba(0, 255, 163, 0.35);
        margin-bottom: 25px !important;
    }
    
    /* 5. Custom Card Melayang untuk Informasi Target */
    .fitness-card {
        background: linear-gradient(145deg, #181d24, #14181f);
        border: 1px solid #222933;
        border-left: 4px solid #00ffa3; /* Aksen garis hijau mint di kiri */
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 20px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
    }
    
    /* 6. Custom Chat Bubble - User (Siswa) */
    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: #1c232c !important;
        border: 1px solid #2a3442 !important;
        border-radius: 14px !important;
    }
    
    /* 7. Custom Chat Bubble - Assistant (Coach AI) */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background-color: #13171c !important;
        border: 1px solid #1f242d !important;
        border-radius: 14px !important;
    }
    
    /* 8. Kotak Input Chat Keren di Bawah */
    .stChatInput textarea {
        background-color: #13171c !important;
        color: #e3e6e8 !important;
        border: 1px solid #222933 !important;
        border-radius: 12px !important;
        padding: 12px !important;
    }
    
    .stChatInput textarea:focus {
        border-color: #00ffa3 !important;
        box-shadow: 0 0 15px rgba(0, 255, 163, 0.25) !important;
    }
    
    /* 9. Mempercantik Tampilan Tombol/Widget Streamlit (Untuk Halaman Kalkulator) */
    .stNumberInput div div input {
        background-color: #13171c !important;
        color: #00ffa3 !important;
        border: 1px solid #222933 !important;
        border-radius: 8px !important;
        font-weight: bold !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)
API_KEY = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=API_KEY)

# Membaca database lokal (JSON) langsung sebagai Teks String
try:
    with open("database_chatbot.json", "r") as file:
        data_sekolah = file.read() 
except FileNotFoundError:
    data_sekolah = "Database belum tersedia."

# Contexting / Aturan Main AI bertema Fitness Coach
instruksi_sistem = f"""
Kamu adalah "Discipline Fitness Coach", asisten pribadi untuk melacak program diet dan olahraga user.
Gunakan gaya bicara yang memotivasi, tegas, disiplin, namun tetap ramah.

Jawab pertanyaan HANYA berdasarkan data program berikut ini:
{data_sekolah}

Jika ada yang bertanya di luar data program tersebut (seperti hal umum di luar diet/olahraga ini), jawab dengan sopan bahwa fokus kamu saat ini adalah mengawal konsistensi program diet dan olahraga ini.
"""
# Tampilan Dashboard Ringkas ala Aplikasi Pro
st.markdown(
    """
    <div class="fitness-card">
        <h4 style="margin:0; color:#00ffa3;">📈 STATUS PROGRAM AKTIF</h4>
        <p style="margin:5px 0 0 0; font-size:14px; color:#a3aab0;">
            🎯 <b>Target Kalori:</b> 1,800 - 2,000 kkal | 🍗 <b>Target Protein:</b> 140g Harian<br>
            🏃‍♂️ <b>Fokus Utama:</b> Konsistensi Cardio & Pengembangan Skill (Basket / Running)
        </p>
    </div>
    """, 
    unsafe_allow_html=True
)
# ==========================================
# 2. MEMORI CHAT (SESSION STATE)
# ==========================================
if "riwayat_chat" not in st.session_state:
    st.session_state.riwayat_chat = [
        {"role": "assistant", "teks": "🔥 *Program Disiplin Aktif!* Halo! Aku adalah Fitness Coach pribadimu. Siap nge-track target 1800-2000 kkal, protein 140g, dan jadwal kardio/basket lu hari ini. Ada yang mau dikonsultasikan?"}
    ]

# Tampilkan kembali semua pesan lama ke layar browser
for msg in st.session_state.riwayat_chat:
    with st.chat_message(msg["role"]):
        st.markdown(msg["teks"])

# ==========================================
# 3. KOTAK INPUT & LOGIKA BALASAN
# ==========================================
pertanyaan = st.chat_input("Tulis pertanyaanmu di sini...")

if pertanyaan:
    # A. Tampilkan dan simpan pesan User ke layar & memori
    with st.chat_message("user"):
        st.markdown(pertanyaan)
    st.session_state.riwayat_chat.append({"role": "user", "teks": pertanyaan})

    # B. Gabungkan konteks (Metode Teks String Tunggal - Anti Error Validasi)
    # Kita batasi riwayat chat terakhir saja supaya kuota gratisan aman dan hemat token
    konteks_lengkap = instruksi_sistem + "\n\nBerikut riwayat percakapan singkat:\n"
    for msg in st.session_state.riwayat_chat[-3:]:
        peran = "User" if msg["role"] == "user" else "Model"
        konteks_lengkap += f"{peran}: {msg['teks']}\n"
    
    konteks_lengkap += "\nBerikan jawaban singkat sesuai data sekolah diatas."

    # C. Panggil AI Gemini (Balik ke model 2.5-flash-lite tapi dengan teks hemat)
    with st.chat_message("assistant"):
        with st.spinner("Sedang berpikir..."):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash-lite",  # Balik ke model bawaan guru lu
                    contents=konteks_lengkap
                )
                jawaban = response.text
            except Exception as e:
                jawaban = f"Waduh, ada error sistem nih: {e}"
            
            st.markdown(jawaban)

    # D. Simpan pesan Bot ke dalam memori
    st.session_state.riwayat_chat.append({"role": "assistant", "teks": jawaban})