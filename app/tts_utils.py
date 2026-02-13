# app/tts_utils.py
import os
from gtts import gTTS
from pydub import AudioSegment

# 🔴 IMPORTANT: FFmpeg path (Windows)
AudioSegment.converter = r"C:\Users\CW\Downloads\ffmpeg-8.0.1-essentials_build\ffmpeg-8.0.1-essentials_build\bin\ffmpeg.exe"

def generate_tts(text, lang="en", pitch_steps=0.0, speed=1.0, filename="assets/output/temp.mp3"):
    """
    Generate TTS MP3 with pitch and speed adjustment
    """
    # Ensure output folder exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    # Generate initial MP3 using gTTS
    tts = gTTS(text=text, lang=lang)
    temp_file = filename.replace(".mp3", "_tmp.mp3")
    tts.save(temp_file)

    # Load audio with pydub (NOW ffmpeg is found ✅)
    audio = AudioSegment.from_file(temp_file)

    # Pitch adjustment
    if pitch_steps != 0:
        new_frame_rate = int(audio.frame_rate * (2 ** (pitch_steps / 12)))
        audio = audio._spawn(audio.raw_data, overrides={"frame_rate": new_frame_rate})
        audio = audio.set_frame_rate(44100)

    # Speed adjustment
    if speed != 1.0:
        audio = audio.speedup(playback_speed=speed)

    # Save final MP3
    audio.export(filename, format="mp3")
    os.remove(temp_file)
    return filename
