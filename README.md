# Malayalam → English Voice Translator (Speech-to-Speech)

This project performs **real-time Malayalam speech translation to English**, along with natural language **post-processing** and **speech synthesis**.  
The system directly converts spoken Malayalam audio into **clear, fluent English output**, making it useful for communication, accessibility, and language learning scenarios.

---

## 🎯 Project Goal

Enable Malayalam speakers to:
- Speak naturally in Malayalam
- Instantly receive meaningful English translation
- Hear the translated speech in clear English audio

---

## 🚀 System Workflow

**Malayalam Speech → Whisper Translation → English Text → Rewrite Model → Text-to-Speech**

| Stage | Model / Tool | Purpose |
|------|--------------|---------|
| Speech Recognition + Translation | **Whisper (large-v3)** via Faster-Whisper | Direct Malayalam → English translation |
| Post-Processing (Rewriting) | **FLAN-T5 Large** | Smooths grammar, tone, and fluency |
| Speech Output | **gTTS** | Generates English speech audio |

---

## 🛠 Tech Stack

| Component | Technology |
|----------|------------|
| Speech-to-Text Translation | Faster-Whisper |
| Language Rewrite (NLG) | FLAN-T5 Large |
| Text-to-Speech | Google gTTS |
| Web UI | Streamlit |
| Evaluation | BLEU, BERTScore, MiniLM Similarity, Latency |

---

## 📦 Features

- Record voice directly inside the browser
- High-quality Malayalam → English translation
- Automatic rewriting for smooth spoken English
- Option to listen to generated English audio
- Clean, simple user interface

---

## 📊 Evaluation Metrics

| Metric | Score | Description |
|-------|-------|-------------|
| **BLEU Score** | **38.81** | Good match with human reference translations |
| **MiniLM Semantic Similarity** | **0.829** | Meaning consistency between reference and output |
| **BERTScore F1** | **0.955** | Strong semantic alignment |
| **Latency** | **~4 seconds** | End-to-end processing per utterance |

---

## 🖥 Deployment

This project is deployed on **Streamlit**.

---

## Author

**Mohamed Dilrose P M**  
M.Sc. Statistics | Data Scientist
[mohameddilrose2018@gmail.com]  
[https://www.linkedin.com/in/mohamed-dilrose-365554230/]  

---

