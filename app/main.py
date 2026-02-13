import streamlit as st
from utils import detect_language, detect_emotions
from audio_agent import multi_emotion_tts

st.set_page_config(page_title="Multilingual Emotion TTS", layout="wide")
st.title("🌐 Multilingual Emotion TTS with Colored Language Detection")

# User Input
text = st.text_area("Enter text in any language:")

# Pitch and speed sliders
pitch = st.slider("Pitch adjustment (-12 to +12 semitones)", -12, 12, 0)
speed = st.slider("Speed adjustment (0.5x - 2x)", 0.5, 2.0, 1.0)

if st.button("Generate Audio"):
    if text.strip():
        outputs, lang, emotions = multi_emotion_tts(text, pitch=pitch, speed=speed)

        # Display detected language with color
        lang_colors = {
            "en": "#a8e6cf", "ur": "#ffd3b6", "hi": "#ffaaa5",
            "zh-cn": "#dcedc1", "es": "#ff8b94", "fr": "#c1f0f6",
            "ar": "#f6d6ad", "ru": "#f0c987"
        }
        color = lang_colors.get(lang.lower(), "#cccccc")
        st.markdown(
            f'<div style="background-color:{color}; padding:8px; border-radius:5px; font-weight:bold;">Detected Language: {lang}</div>',
            unsafe_allow_html=True
        )

        st.markdown("**Detected Emotions:** " + ", ".join(emotions))

        for i, file in enumerate(outputs):
            st.audio(file, format="audio/mp3")
    else:
        st.warning("Please enter some text!")
