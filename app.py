import streamlit as st
import os
import sys

# Add project root to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(project_root)

from src.speech_to_text import translate_audio
from src.text_to_speech import text_to_speech

# ---------------- STYLE ----------------
st.markdown("""
<style>
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .subtitle {
        text-align: center;
        font-size: 18px;
        opacity: 0.7;
        margin-bottom: 30px;
    }
    .footer {
        text-align: center;
        font-size: 13px;
        margin-top: 40px;
        opacity: 0.6;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- PAGE ----------------
st.markdown('<div class="title">Malayalam → English Voice Translator</div>', unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Speak in Malayalam. Get fluent English instantly.</div>", unsafe_allow_html=True)

with st.expander("Instructions"):
    st.write("""
    - Click **Record** and speak in Malayalam.
    - Stop recording when done.
    - The system will translate your speech to English.
    - Listen to the translated English audio.
    """)

st.subheader("Record Your Voice")

# ✅ Native Streamlit audio input
audio_bytes = st.audio_input("Record Malayalam speech")

if audio_bytes is not None:
    st.audio(audio_bytes, format="audio/wav")

    recorded_audio_path = os.path.join(project_root, "data", "raw", "recorded.wav")
    os.makedirs(os.path.dirname(recorded_audio_path), exist_ok=True)

    with open(recorded_audio_path, "wb") as f:
        f.write(audio_bytes.getbuffer())

    st.write("Translating...")
    eng_text = translate_audio(audio_path=recorded_audio_path)

    st.subheader("Translated Text")
    st.write(eng_text)

    audio_out = text_to_speech(eng_text)

    st.subheader("Play Translated Audio")
    st.audio(audio_out, format="audio/wav")

st.markdown("<div class='footer'>✨ Built with clarity, not chaos ✨</div>", unsafe_allow_html=True)
