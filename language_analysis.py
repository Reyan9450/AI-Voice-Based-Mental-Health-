import nltk
from textblob import TextBlob
import numpy as np

nltk.download('punkt')
nltk.download('punkt_tab')

def analyze_language(text):
    blob = TextBlob(text)
    sentences = nltk.sent_tokenize(text)
    words = text.lower().split()

    return {
        "sentiment_polarity": round(blob.sentiment.polarity, 3),
        "sentiment_subjectivity": round(blob.sentiment.subjectivity, 3),
        "self_reference_count": sum(words.count(w) for w in ["i","me","my","myself"]),
        "absolutist_word_count": sum(words.count(w) for w in ["always","never","nothing","completely","totally"]),
        "sentence_length_variability": round(np.std([len(s.split()) for s in sentences]), 2) if sentences else 0
    }
