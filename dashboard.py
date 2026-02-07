import streamlit as st
import tempfile
import json
import whisper
import pandas as pd

from audio_processing import load_and_clean_audio
from voice_biomarkers import extract_features, detect_emotion, emotion_timeline, compute_biomarkers
from language_analysis import analyze_language
from summary_generator import generate_clinical_summary

st.set_page_config(page_title="AI Mental Health Voice Analyzer", layout="wide")

st.title("🧠 AI Voice-Based Mental Health Support Dashboard")
st.caption("Behavioral signal analysis for clinician support — not a diagnostic tool.")

# ---------- FILE UPLOAD ----------
uploaded_file = st.file_uploader("🎧 Upload an audio file", type=["wav", "mp3"])

if uploaded_file:
    st.audio(uploaded_file, format="audio/mp3")

    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(uploaded_file.read())
        audio_path = tmp.name

    if st.button("🔍 Run Analysis"):
        with st.spinner("Analyzing audio..."):

            # -------- AUDIO PROCESSING --------
            audio, sr = load_and_clean_audio(audio_path)

            # -------- VOICE FEATURES --------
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

            # -------- SPEECH TO TEXT --------
            stt_model = whisper.load_model("base")
            transcript = stt_model.transcribe(audio_path)["text"]

            # -------- LANGUAGE ANALYSIS --------
            language_markers = analyze_language(transcript)
            report.update(language_markers)

            # -------- SUMMARY --------
            summary = generate_clinical_summary(report, language_markers)

        # ---------- RESULTS DISPLAY ----------
        st.success("Analysis Complete!")

        st.header("📄 Clinician Support Summary")
        st.info(summary)

        st.header("🎤 Voice Biomarkers")
        col1, col2, col3 = st.columns(3)
        col1.metric("Pitch Variability", report["pitch_variability"])
        col2.metric("Energy Variability", report["energy_variability"])
        col3.metric("Pause Ratio", report["pause_ratio"])

        st.header("📝 Language Biomarkers")
        col4, col5, col6 = st.columns(3)
        col4.metric("Sentiment Polarity", report["sentiment_polarity"])
        col5.metric("Self References", report["self_reference_count"])
        col6.metric("Sentence Variability", report["sentence_length_variability"])

        st.header("📊 Emotion Timeline")
        df = pd.DataFrame(timeline)
        st.line_chart(df.set_index("start_sec")["confidence"])

        st.header("🗣 Transcript")
        st.text_area("Conversation Transcript", transcript, height=200)

        st.download_button("📥 Download Full Report", json.dumps(report, indent=2), "report.json")

else:
    st.info("Upload an audio file to begin analysis.")
