import librosa
import numpy as np
import torch
from transformers import Wav2Vec2FeatureExtractor, Wav2Vec2ForSequenceClassification

MODEL_NAME = "ehcalabres/wav2vec2-lg-xlsr-en-speech-emotion-recognition"

feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(MODEL_NAME)
model = Wav2Vec2ForSequenceClassification.from_pretrained(MODEL_NAME)

def extract_features(y, sr):
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_vals = pitches[magnitudes > np.percentile(magnitudes, 75)]
    rms = librosa.feature.rms(y=y)
    zcr = librosa.feature.zero_crossing_rate(y)

    intervals = librosa.effects.split(y, top_db=25)
    speech_duration = sum((end - start) for start, end in intervals) / sr
    total_duration = len(y) / sr

    return {
        "avg_pitch": float(np.mean(pitch_vals)) if len(pitch_vals) > 0 else 0,
        "energy_mean": float(np.mean(rms)),
        "zcr_mean": float(np.mean(zcr)),
        "pause_ratio": 1 - (speech_duration / total_duration)
    }

def detect_emotion(y, sr):
    inputs = feature_extractor(y, sampling_rate=sr, return_tensors="pt", padding=True)
    with torch.no_grad():
        logits = model(**inputs).logits
    probs = torch.nn.functional.softmax(logits, dim=-1)
    predicted_id = torch.argmax(probs).item()
    return model.config.id2label[predicted_id], probs[0][predicted_id].item()

def emotion_timeline(y, sr, segment_duration=5):
    segment_length = segment_duration * sr
    timeline = []
    for start in range(0, len(y), segment_length):
        segment = y[start:start + segment_length]
        if len(segment) < sr:
            continue
        emo, conf = detect_emotion(segment, sr)
        timeline.append({
            "start_sec": round(start / sr, 2),
            "end_sec": round((start + segment_length) / sr, 2),
            "emotion": emo,
            "confidence": round(conf, 2)
        })
    return timeline

def compute_biomarkers(y, sr, timeline):
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_vals = pitches[magnitudes > np.percentile(magnitudes, 75)]
    rms = librosa.feature.rms(y=y)[0]

    intervals = librosa.effects.split(y, top_db=25)
    speech_duration = sum((end - start) for start, end in intervals) / sr
    total_duration = len(y) / sr

    emotions = [seg["emotion"] for seg in timeline]
    emotion_changes = sum(1 for i in range(1, len(emotions)) if emotions[i] != emotions[i-1])

    return {
        "pitch_variability": float(np.std(pitch_vals)) if len(pitch_vals) > 0 else 0,
        "energy_variability": float(np.std(rms)),
        "pause_ratio": 1 - (speech_duration / total_duration),
        "emotion_variability_index": emotion_changes / len(emotions)
    }
