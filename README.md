# 🎙️ Multilingual Emotion-Aware Text-to-Speech (TTS)

A Streamlit-based AI application that converts user text into speech with:

- 🌍 Automatic language detection  
- 🎭 Emotion detection (happy, sad, angry, excited)  
- 🎚️ Adjustable pitch and playback speed  
- 🔊 Separate MP3 output for each detected emotion  

This project demonstrates multilingual audio generation with emotion-aware voice modulation.

---

## 🚀 Features

- Automatic detection of input language
- Multi-emotion detection from text
- Generates separate audio for each emotion
- Pitch control using semitone adjustment
- Speed control for speech playback
- Interactive Streamlit web interface

---

## 🧠 Tech Stack

- Python 3.10+
- Streamlit
- gTTS (Google Text-to-Speech)
- Pydub (Audio processing)
- FFmpeg (System dependency)

---

## ⚠️ IMPORTANT: FFmpeg IS REQUIRED

This project **WILL NOT RUN** unless **FFmpeg** is installed on your system.

FFmpeg is required by **Pydub** to process MP3 audio files.  
It **cannot be installed using `pip`**.

---

## 🔗 Download FFmpeg (Windows)

👉 **Official & Recommended Source:**  
https://www.gyan.dev/ffmpeg/builds/

### ✅ What to Download
- Download: **`ffmpeg-release-essentials.zip`**

---

## 🛠️ FFmpeg Installation (Windows)

1. Download `ffmpeg-release-essentials.zip`
2. Extract the ZIP file
3. Open the extracted folder
4. Navigate to:
5. Ensure this folder contains:
- `ffmpeg.exe`
- `ffprobe.exe`
- `ffplay.exe`

### Option A (Recommended)
Add the `bin` folder to your **System PATH**

### Option B
Manually reference the FFmpeg path inside `tts_utils.py`

⚠️ Without FFmpeg, the app will throw runtime errors.

---

## 📦 Installation

```bash
git clone https://github.com/ifrahgul/emotion-detection.git
cd emotion-detection
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

Known About it:
FFmpeg must be installed manually on every system
Application will not work without FFmpeg
Internet connection required for gTTS

````

