# app/utils.py
from langdetect import detect
from textblob import TextBlob

def detect_language(text):
    """Detect the language of the text."""
    try:
        lang = detect(text)
        return lang
    except:
        return "en"

def detect_emotions(text):
    """
    Detect emotions in text.
    Returns a list of emotions: happy, sad, angry, neutral
    """
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    emotions = []
    if polarity > 0.3:
        emotions.append("happy")
    if polarity < -0.3:
        emotions.append("sad")
    if polarity > 0.6:
        emotions.append("excited")
    if polarity < -0.6:
        emotions.append("angry")
    if not emotions:
        emotions.append("neutral")
    return emotions
