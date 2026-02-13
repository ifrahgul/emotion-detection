# app/audio_agent.py
import os
from utils import detect_language, detect_emotions
from tts_utils import generate_tts

def multi_emotion_tts(text, pitch=0.0, speed=1.0):
    """
    Auto-detect language and multiple emotions.
    Generates separate MP3 files for each emotion with pitch & speed adjustment.
    Returns:
        outputs: list of generated MP3 file paths
        lang: detected language
        emotions: list of detected emotions
    """
    lang = detect_language(text)
    emotions = detect_emotions(text)
    outputs = []

    for idx, emotion in enumerate(emotions):
        # Adjust pitch by emotion
        emotion_pitch = pitch
        if emotion == "happy": emotion_pitch += 2.0
        if emotion == "sad": emotion_pitch -= 2.0
        if emotion == "angry": emotion_pitch += 4.0
        if emotion == "excited": emotion_pitch += 3.0

        # Output filename
        filename = os.path.join("assets/output", f"{emotion}_{idx}.mp3")

        # Generate TTS
        file_path = generate_tts(text, lang=lang, pitch_steps=emotion_pitch, speed=speed, filename=filename)
        outputs.append(file_path)

    return outputs, lang, emotions
