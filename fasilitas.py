import streamlit as st
import pandas as pd

st.set_page_config(page_title="Rencana Workout")
st.title("🏋️ Rencana Workout & Kardio Mingguan")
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

st.write("Jadwal latihan terstruktur untuk menjaga kapasitas kardio (Running & Basket) dan pembentukan disiplin:")

# Membuat data tabel jadwal
jadwal_data = {
    "Hari": ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"],
    "Jenis Latihan": ["Cardio Running", "Calisthenics", "Basket Drilling", "Istirahat Aktif", "Speed Running", "Sparring Basket", "Rest Day"],
    "Detail Aktivitas": [
        "Lari pagi durasi 30-45 menit stabil.",
        "Push up, Pull up, dan Core training.",
        "Latihan skill, dribble, dan shooting basket.",
        "Jalan santai atau mobilitas ringan untuk recovery.",
        "Sesi lari cepat / interval speed training.",
        "Game mandiri atau sparring basket tim.",
        "Pemulihan otot total, tidur cukup."
    ],
    "Status": ["🔥 Tinggi", "⚡ Sedang", "🔥 Tinggi", "🟢 Ringan", "🔥 Tinggi", "🔥 Tinggi", "😴 Istirahat"]
}

df = pd.DataFrame(jadwal_data)

# Menampilkan tabel di Streamlit
st.dataframe(df, use_container_width=True)

st.markdown("""
### 🧠 Prinsip Utama Program:
> *"Disiplin dibentuk dari tindakan berulang yang dilakukan secara konsisten, bahkan ketika motivasi sedang tidak ada."*
""")