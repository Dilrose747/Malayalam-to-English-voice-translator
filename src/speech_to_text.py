from faster_whisper import WhisperModel
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Use GPU with mixed precision for speed + accuracy
model = WhisperModel("large-v3", device="cpu", compute_type="int8")

tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-large")
rewrite_model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-large").to("cpu")
rewrite_model.eval()

def rewrite(text):
    prompt = (
        "Rewrite the following English sentence to sound natural and fluent "
        "while preserving the exact meaning. Do not add or remove information.\n\n"
        f"Sentence: {text}\n\nRewritten:"
    )
    inputs = tokenizer(prompt, return_tensors="pt").to("cpu")
    outputs = rewrite_model.generate(**inputs, max_new_tokens=120, temperature=0.2, top_p=1.0, do_sample = False)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

def translate_audio(
    audio_path="C:/Users/Dilrose/Downloads/voice/data/raw/recording.wav"
):
    print(f"Loading Faster-Whisper model")

    # Step 2: English Translation
    print(f"Translating...")
    en_segments, en_info = model.transcribe(
        audio_path,
        language="ml",
        task="translate",
        beam_size=1,
        best_of=1,
        vad_filter=True,
    )

    en_text = "".join(segment.text for segment in en_segments).strip()

    print("Rewriting translation to sound natural...")
    cleaned_en_text = rewrite(en_text)

    print("\n=== English Translation (Cleaned) ===")
    print(cleaned_en_text)

    return cleaned_en_text

if __name__ == "__main__":
    eng = translate_audio()
