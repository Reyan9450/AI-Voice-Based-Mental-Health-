import numpy as np
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')

grandiosity_words = [
    "best", "greatest", "powerful", "famous", "millionaire",
    "unstoppable", "genius", "special", "chosen", "top"
]

def speech_rate(word_count, duration):
    return word_count / duration if duration > 0 else 0

def detect_grandiosity(text):
    words = text.lower().split()
    return sum(w in grandiosity_words for w in words)

def topic_drift(sentences):
    if len(sentences) < 2:
        return 0
    vec = TfidfVectorizer().fit_transform(sentences)
    sims = [cosine_similarity(vec[i], vec[i+1])[0][0] for i in range(len(sentences)-1)]
    return 1 - np.mean(sims)

def manic_correlation(signals):
    weights = {
        "Rapid Speech": 2,
        "Reduced Pauses": 2,
        "High Vocal Energy": 1.5,
        "Elevated Emotional Intensity": 1.5,
        "Grandiosity Language": 2,
        "Flight of Ideas": 2
    }
    score = sum(weights.get(s, 0) for s in signals)
    return round(min(score / 10, 1.0), 2)

def analyze_mania_segments(timeline, transcript, report):
    sentences = nltk.sent_tokenize(transcript)
    drift_score = topic_drift(sentences)

    results = []

    words = transcript.split()
    avg_words_per_segment = len(words) // max(len(timeline), 1)

    for seg in timeline:
        signals = []

        # Estimate speech rate
        rate = speech_rate(avg_words_per_segment, seg["end_sec"] - seg["start_sec"])
        if rate > 3.5:
            signals.append("Rapid Speech")

        if report.get("pause_ratio", 1) < 0.15:
            signals.append("Reduced Pauses")

        if report.get("energy_variability", 0) > 0.01:
            signals.append("High Vocal Energy")

        if report.get("pitch_variability", 0) > 40:
            signals.append("Elevated Emotional Intensity")

        if detect_grandiosity(transcript) > 2:
            signals.append("Grandiosity Language")

        if drift_score > 0.6:
            signals.append("Flight of Ideas")

        correlation = manic_correlation(signals)

        results.append({
            "start_sec": seg["start_sec"],
            "end_sec": seg["end_sec"],
            "signals": signals,
            "mania_correlation": correlation
        })

    return results
