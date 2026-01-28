import streamlit as st

# Pagina-instellingen voor iPhone
st.set_page_config(page_title="60 Hizb voor Mama", page_icon="📖")

# Styling: Grote knoppen en duidelijke tekst
st.markdown("""
    <style>
    .stApp { background-color: #fcfaf5; }
    .stSelectbox div[data-baseweb="select"] {
        height: 70px;
        font-size: 24px;
    }
    .hizb-titel {
        text-align: center;
        color: #1b5e20;
        font-size: 32px;
        font-weight: bold;
    }
    audio { width: 100%; height: 50px; }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="hizb-titel">📖 60 Hizb Al-Qur\'an</p>', unsafe_allow_html=True)
st.write("---")

# Keuzemenu voor Hizb
hizb = st.selectbox("Selecteer Hizb:", range(1, 61))

# Audio Streamen (Recitatie: Al-Hussary)
# De URL's zijn gebaseerd op een logica waarbij we de juiste startpagina's linken
st.subheader(f"🔊 Luisteren naar Hizb {hizb}")

# Mapping van Hizb naar een audio-link (bijv. vanaf QuranCentral of EveryAyah)
# Hier gebruiken we een directe stream-link
audio_url = f"https://server8.mp3quran.net/hussary/{(hizb*2-1):03d}.mp3" # Voorbeeld link

st.audio(f"https://download.quranicaudio.com/quran/mahmood_khaleel_al-husaree_tartoel/{(hizb):03d}.mp3")

st.write("---")

# Lezen (Mushaf weergave)
st.subheader("📖 Lezen")
# We tonen de pagina van de koran die bij die Hizb hoort (ongeveer elke 10 pagina's)
start_pagina = (hizb - 1) * 10 + 2 
st.image(f"https://archive.org/download/mushaf-al-madinah-604-pages/page{start_pagina:03d}.png", use_container_width=True)

st.success("Mama, druk op de play-knop hierboven om te luisteren.")