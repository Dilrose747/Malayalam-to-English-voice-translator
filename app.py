import streamlit as st
import os
import sys
from audiorecorder import audiorecorder
from io import BytesIO

# Add project root to Python path so imports actually work
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(project_root)

from src.speech_to_text import translate_audio
from src.text_to_speech import text_to_speech

# Custom CSS to not look like default Streamlit sadness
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
    .section-title {
    font-size: 20px;
    font-weight: 600;
    margin-top: 25px;
    }
    .result-box {
        background-color: #F7F7F7;
        padding: 15px;
        border-radius: 8px;
        font-size: 18px;
        border: 1px solid #DDD;
    }
    .footer {
        text-align: center;
        font-size: 13px;
        margin-top: 40px;
        opacity: 0.6;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- PAGE CONTENT ----------------
st.markdown('<div class="title">Malayalam → English Voice Translator</div>', unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Speak in Malayalam. Get fluent English instantly.</div>", unsafe_allow_html=True)

with st.expander("Instructions"):
    st.write("""
    - Click **Start Recording** and speak in Malayalam.
    - Click **Stop Recording** to finish.
    - The system will translate your speech directly to English.
    - Play the generated English speech output.
    """)

st.write("")

st.subheader("Record Your Voice")
audio = audiorecorder("Start Recording", "Stop Recording")

if len(audio) > 0:
    # Convert AudioSegment to WAV bytes
    wav_bytes = BytesIO()
    audio.export(wav_bytes, format="wav")
    wav_bytes.seek(0)

    st.audio(wav_bytes, format="audio/wav")

    # Save to file for Whisper translation
    recorded_audio_path = os.path.join(project_root, "data", "raw", "recorded.wav")
    with open(recorded_audio_path, "wb") as f:
        f.write(wav_bytes.read())

    st.write("Translating...")
    eng_text = translate_audio(audio_path=recorded_audio_path)

    st.subheader("Translated Text")
    st.write(eng_text)

    from src.text_to_speech import text_to_speech
    audio_out = text_to_speech(eng_text)

    st.subheader("Play Translated Audio")
    st.audio(audio_out, format="audio/wav")


# ---------------- FOOTER ----------------
st.markdown("<div class='footer'>✨ Built with clarity, not chaos ✨</div>", unsafe_allow_html=True)
