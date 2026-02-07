import json
import whisper
from audio_processing import load_and_clean_audio
from voice_biomarkers import extract_features, detect_emotion, emotion_timeline, compute_biomarkers
from language_analysis import analyze_language
from summary_generator import generate_clinical_summary

AUDIO_PATH = "./audio/Onboarding-demo-11-5-25.mp3"

audio, sr = load_and_clean_audio(AUDIO_PATH)

features = extract_features(audio, sr)
emotion, confidence = detect_emotion(audio, sr)
timeline = emotion_timeline(audio, sr)
biomarkers = compute_biomarkers(audio, sr, timeline)

report = {
    "dominant_emotion_label": emotion,
    "emotion_confidence": round(confidence, 2),
    **features,
    **biomarkers
}

stt_model = whisper.load_model("base")
transcript = stt_model.transcribe(AUDIO_PATH)["text"]
language_markers = analyze_language(transcript)
report.update(language_markers)

summary = generate_clinical_summary(report, language_markers)

print("\n--- CLINICAL SUMMARY ---\n", summary)

json.dump(timeline, open("emotion_timeline.json","w"), indent=2)
json.dump(report, open("voice_biomarker_report.json","w"), indent=2)
open("clinical_summary.txt","w").write(summary)
open("transcript.txt","w").write(transcript)
