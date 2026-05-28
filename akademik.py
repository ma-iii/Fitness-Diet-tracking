import streamlit as st

st.set_page_config(page_title="Nutrisi & Diet Tracker")
st.title("🥑 Tracker Nutrisi & Diet Harian")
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
st.markdown("""
### Target Harian Lu:
* **Kalori:** 1,800 - 2,000 kkal  
* **Protein:** 140 Gram  
""")

st.subheader("📊 Kalkulator Progres Protein Harian")
st.write("Masukkan makanan yang udah lu makan hari ini buat ngitung sisa target protein harian:")

# Input Interaktif
dada_ayam = st.number_input("Jumlah Dada Ayam (per 100g, ~31g Protein):", min_value=0, value=0, step=1)
telur = st.number_input("Jumlah Telur Rebus (butir, ~6g Protein):", min_value=0, value=0, step=1)
susu = st.number_input("Jumlah Susu Protein / Scoop (~25g Protein):", min_value=0, value=0, step=1)

# Logika Hitung
total_protein_sekarang = (dada_ayam * 31) + (telur * 6) + (susu * 25)
target_protein = 140
sisa_protein = max(0, target_protein - total_protein_sekarang)

st.write("---")
st.metric(label="Total Protein Terpenuhi", value=f"{total_protein_sekarang} g", delta=f"{total_protein_sekarang - target_protein} g dari target")

if total_protein_sekarang >= target_protein:
    st.success("🎉 GOKIL! Target protein 140g hari ini udah TERPENUHI! Otot aman gng!")
else:
    st.info(f"💡 Lu butuh **{sisa_protein} g** protein lagi buat capai target hari ini. Jangan lupa makan!")