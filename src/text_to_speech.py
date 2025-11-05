import os
from gtts import gTTS

def text_to_speech(
    text,
    output_path="C:/Users/Dilrose/Downloads/voice/data/processed/translated.wav"
    ):
    text = text.strip()
    if not text:
        raise ValueError("Empty text provided to text_to_speech().")

    # Ensure output folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    tts = gTTS(text=text, lang="en")
    tts.save(output_path)

    print(f"[TTS] Saved spoken translation to: {output_path}")
    return output_path
