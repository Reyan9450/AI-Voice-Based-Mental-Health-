import streamlit as st
import tempfile
import json
import whisper
import pandas as pd
import librosa
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import altair as alt
import io
import os
from docx import Document
from docx.shared import Inches

from audio_processing import load_and_clean_audio
from voice_biomarkers import extract_features, detect_emotion, emotion_timeline, compute_biomarkers
from language_analysis import analyze_language
from summary_generator import generate_clinical_summary
from mania_detection import analyze_mania_segments

st.set_page_config(page_title="AI Mental Health Voice Analyzer", layout="wide")

st.title("🧠 AI Voice-Based Mental Health Support Dashboard")
st.caption("Behavioral signal analysis for clinician support — not a diagnostic tool.")

# ---------- HELPER FOR TIME-SERIES ----------
def extract_time_series(audio, sr):
    pitches, magnitudes = librosa.piptrack(y=audio, sr=sr)
    pitch_track = []
    for i in range(pitches.shape[1]):
        index = magnitudes[:, i].argmax()
        pitch = pitches[index, i]
        pitch_track.append(pitch if pitch > 0 else np.nan)

    rms = librosa.feature.rms(y=audio)[0]
    times = librosa.times_like(rms, sr=sr)

    return times, np.array(pitch_track[:len(times)], dtype=float), rms


# ---------- COLOR PALETTE ----------
PALETTE = sns.color_palette("Set2").as_hex()
EMOTION_COLORS = {
    "happy": PALETTE[0],
    "sad": PALETTE[1],
    "angry": PALETTE[2],
    "neutral": PALETTE[3],
    "anxious": PALETTE[4],
    "calm": PALETTE[5]
}


# ---------- FILE UPLOAD ----------
uploaded_file = st.file_uploader("🎧 Upload an audio file", type=["wav", "mp3"])

if uploaded_file:
    st.audio(uploaded_file, format="audio/mp3")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(uploaded_file.read())
        audio_path = tmp.name

    if st.button("🔍 Run Analysis"):
        with st.spinner("Analyzing audio..."):

            audio, sr = load_and_clean_audio(audio_path)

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

            stt_model = whisper.load_model("tiny")
            transcript = stt_model.transcribe(audio_path)["text"]

            language_markers = analyze_language(transcript)
            report.update(language_markers)

            summary = generate_clinical_summary(report, language_markers)
            # --- Mania-linked behavioral signal analysis ---
            try:
                mania_results = analyze_mania_segments(timeline, transcript, report)
                mania_df = pd.DataFrame(mania_results)
            except Exception:
                mania_results = []
                mania_df = pd.DataFrame(mania_results)

        # ---------- RESULTS ----------
        st.success("Analysis Complete!")

        st.header("📄 Clinician Support Summary")
        st.info(summary)

        # -------- Summary Cards --------
        st.header("🔎 Quick Metrics")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Dominant Emotion", report.get("dominant_emotion_label", "N/A"), delta=None)
        c2.metric("Emotion Confidence", f"{report.get('emotion_confidence',0):.2f}", delta=None)
        c3.metric("Stress Level", f"{report.get('mental_health_indicators',{}).get('stress_level',0):.1f}%")
        c4.metric("Anxiety Level", f"{report.get('mental_health_indicators',{}).get('anxiety_level',0):.1f}%")

        # -------- Voice Biomarkers --------
        st.header("🎤 Voice Biomarkers")
        vb1, vb2, vb3 = st.columns(3)
        vb1.metric("Pitch Variability", report.get("pitch_variability", "N/A"))
        vb2.metric("Energy Variability", report.get("energy_variability", "N/A"))
        vb3.metric("Pause Ratio", report.get("pause_ratio", "N/A"))

        st.markdown("**What this means:** Pitch variability indicates expressiveness; high pause ratio can reflect hesitancy or cognitive load.")

        # -------- Language Biomarkers --------
        st.header("📝 Language Biomarkers")
        lb1, lb2, lb3 = st.columns(3)
        lb1.metric("Sentiment Polarity", report.get("sentiment_polarity", 0))
        lb2.metric("Self References", report.get("self_reference_count", 0))
        lb3.metric("Sentence Variability", report.get("sentence_length_variability", 0))

        st.markdown("**Interpretation:** Positive sentiment suggests better mood; frequent self-references can indicate self-focus.")

        # Small seaborn barplot for language biomarkers
        try:
            lang_labels = ["Sentiment", "Self-Refs", "Sentence Var"]
            lang_values = [
                report.get("sentiment_polarity", 0),
                report.get("self_reference_count", 0),
                report.get("sentence_length_variability", 0)
            ]

            lang_df = pd.DataFrame({"metric": lang_labels, "value": lang_values})
            fig_lang, ax_lang = plt.subplots(figsize=(4, 2))
            sns.barplot(data=lang_df, x="metric", y="value", palette=PALETTE[:3], ax=ax_lang)
            ax_lang.set_ylim(0, max(1, max([abs(v) for v in lang_values]) if any(lang_values) else 1))
            ax_lang.set_title("Language Biomarkers")
            for i, v in enumerate(lang_values):
                ax_lang.text(i, v + 0.01, f"{v:.2f}" if isinstance(v, float) else str(v), ha='center', fontsize=8)

            st.pyplot(fig_lang)
        except Exception:
            pass

        # -------- Main Area Overview & Emotion Timeline --------
        st.header("🎯 Session Overview")
        st.markdown("A consolidated view of emotion confidence over time and quick sparklines for core signals.")

        left, center, right = st.columns([1, 2, 1])

        # Left: small sparklines for quick glance
        def make_sparkline(values, color):
            df_s = pd.DataFrame({"x": np.arange(len(values)), "y": values})
            chart = alt.Chart(df_s).mark_area(opacity=0.6, interpolate='monotone', color=color).encode(
                x=alt.X('x', axis=None),
                y=alt.Y('y', axis=None)
            ).properties(height=80)
            return chart

        # build small series safely
        try:
            times, pitch_track, rms = extract_time_series(audio, sr)
            pitch_norm = np.nan_to_num((pitch_track - np.nanmin(pitch_track)) / (np.nanmax(pitch_track) - np.nanmin(pitch_track) + 1e-6))
            rms_norm = (rms - np.min(rms)) / (np.max(rms) - np.min(rms) + 1e-6)
        except Exception:
            pitch_norm = np.zeros(30)
            rms_norm = np.zeros(30)

        with left:
            st.subheader("Pitch (spark)")
            st.altair_chart(make_sparkline(pitch_norm, PALETTE[2]), use_container_width=True)
            st.subheader("Energy (spark)")
            st.altair_chart(make_sparkline(rms_norm, PALETTE[3]), use_container_width=True)

        # Center: area chart of emotion confidence over time
        with center:
            st.subheader("Emotion Confidence Over Time")
            try:
                df = pd.DataFrame(timeline)
                df['mid_sec'] = (df['start_sec'] + df['end_sec']) / 2
                area = alt.Chart(df).mark_area(line={'color':'#2a9df4'}, opacity=0.25, interpolate='monotone').encode(
                    x=alt.X('mid_sec', title='Time (s)'),
                    y=alt.Y('confidence', title='Confidence')
                ).properties(height=220)
                line = alt.Chart(df).mark_line(color='#1f77b4').encode(x='mid_sec', y='confidence')
                st.altair_chart(area + line, use_container_width=True)
            except Exception:
                st.info("No timeline data to plot.")

        # Right: small summary bars
        with right:
            st.subheader("Quick Stats")
            st.write("\n")
            st.metric("Avg Pitch (Hz)", f"{np.nanmean(pitch_track):.1f}" if np.any(pitch_track) else "N/A")
            st.metric("Avg Energy", f"{np.mean(rms):.2f}" if len(rms)>0 else "N/A")
        try:
            df = pd.DataFrame(timeline)
            if not df.empty:
                # Map emotions to color
                df['emotion'] = df['emotion'].astype(str)
                df['color'] = df['emotion'].map(lambda e: EMOTION_COLORS.get(e, PALETTE[0]))
                df['mid_sec'] = (df['start_sec'] + df['end_sec']) / 2

                chart = alt.Chart(df).mark_line(point=True).encode(
                    x=alt.X('mid_sec', title='Time (s)'),
                    y=alt.Y('confidence', title='Confidence'),
                    color=alt.Color('emotion', scale=alt.Scale(domain=list(EMOTION_COLORS.keys()), range=list(EMOTION_COLORS.values())))
                ).properties(width=800, height=250)

                st.altair_chart(chart, use_container_width=True)
                st.markdown("**Explanation:** Each colored line point shows the detected emotion at that time and its confidence. Hover to inspect values.")
            else:
                st.info("No timeline data available.")
        except Exception as e:
            st.warning(f"Could not render emotion timeline: {e}")

        # -------- Behavioral Pattern Timeline (Mania-Linked Signals) --------
        try:
            st.header("🧠 Behavioral Pattern Timeline (Mania-Linked Signals)")

            if not mania_df.empty:
                st.dataframe(mania_df)

                fig5, ax5 = plt.subplots()
                ax5.plot(mania_df["start_sec"], mania_df["mania_correlation"], marker='o')
                ax5.set_title("Mania Pattern Correlation Over Time")
                ax5.set_xlabel("Time (s)")
                ax5.set_ylabel("Correlation Score (0–1)")
                st.pyplot(fig5)

                # Warning indicator
                try:
                    high_risk = mania_df["mania_correlation"].mean()
                    if high_risk > 0.6:
                        st.error("⚠️ Elevated manic speech pattern correlation detected. Clinical review recommended.")
                    elif high_risk > 0.4:
                        st.warning("⚠️ Moderate manic speech pattern indicators present.")
                    else:
                        st.success("No strong manic speech pattern signals detected.")
                except Exception:
                    pass
            else:
                st.info("No mania-linked signals detected for this session.")
        except Exception:
            pass

        # -------- Vocal Dynamics (Seaborn Matplotlib) --------
        st.header("📈 Vocal Signal Dynamics")

        fig, axes = plt.subplots(1, 2, figsize=(12, 3), constrained_layout=True)
        sns.lineplot(x=times, y=pitch_track, ax=axes[0], color=PALETTE[2])
        axes[0].set_title("Pitch Variation Over Time")
        axes[0].set_xlabel("Time (s)")
        axes[0].set_ylabel("Pitch (Hz)")

        sns.lineplot(x=times, y=rms, ax=axes[1], color=PALETTE[3])
        axes[1].set_title("Energy (RMS) Over Time")
        axes[1].set_xlabel("Time (s)")
        axes[1].set_ylabel("RMS Energy")

        st.pyplot(fig)
        st.markdown("**Why it matters:** Large pitch swings often align with emotional expressiveness; energy dips can indicate tiredness or disengagement.")

        # -------- Biomarker Profile (Radar + Bars) --------
        st.header("🧠 Behavioral Biomarker Profile")
        bio_labels = ["Pitch Var", "Energy Var", "Pause Ratio", "Emotion Var"]
        bio_values = [
            report.get("pitch_variability", 0),
            report.get("energy_variability", 0),
            report.get("pause_ratio", 0),
            report.get("emotion_variability_index", 0)
        ]

        # Bar chart (compact)
        bio_df = pd.DataFrame({"metric": bio_labels, "value": bio_values})
        figb, axb = plt.subplots(figsize=(4, 2))
        sns.barplot(data=bio_df, x="metric", y="value", palette=PALETTE[:4], ax=axb)
        axb.set_ylim(0, max(1, max(bio_values)))
        axb.set_title("Key Behavioral Biomarkers")
        for i, v in enumerate(bio_values):
            axb.text(i, v + 0.01, f"{v:.2f}", ha='center', fontsize=8)

        st.pyplot(figb)

        # Radar chart for a quick visual fingerprint
        try:
            import math
            labels = bio_labels
            values = bio_values
            angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
            values += values[:1]
            angles += angles[:1]

            fig_r, ax_r = plt.subplots(figsize=(3, 3), subplot_kw=dict(polar=True))
            ax_r.plot(angles, values, color=PALETTE[1], linewidth=2)
            ax_r.fill(angles, values, color=PALETTE[1], alpha=0.25)
            ax_r.set_xticks(angles[:-1])
            ax_r.set_xticklabels(labels)
            ax_r.set_yticklabels([])
            ax_r.set_title("Biomarker Fingerprint")
            st.pyplot(fig_r)
        except Exception:
            pass

        st.markdown("**Takeaway:** Higher values indicate stronger presence of that behavioral marker; combine metrics for interpretation.")

        # -------- Transcript --------
        st.header("🗣 Transcript")
        st.text_area("Conversation Transcript", transcript, height=200)

        st.download_button("📥 Download Full Report", json.dumps(report, indent=2), "report.json")

        # -------- Export Visualizations to Word (.docx) --------
        if st.button("📄 Export Visualizations to .docx"):
            try:
                # regenerate compact figures for the document
                # behavioral bar
                figb_export, axb_export = plt.subplots(figsize=(4, 2))
                sns.barplot(data=bio_df, x="metric", y="value", palette=PALETTE[:4], ax=axb_export)
                axb_export.set_ylim(0, max(1, max(bio_values)))
                axb_export.set_title("Key Behavioral Biomarkers")

                # language bar
                figl_export, axl_export = plt.subplots(figsize=(4, 2))
                sns.barplot(data=lang_df, x="metric", y="value", palette=PALETTE[:3], ax=axl_export)
                axl_export.set_title("Language Biomarkers")

                # radar export
                try:
                    labels = bio_labels
                    values = bio_values.copy()
                    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
                    values += values[:1]
                    angles += angles[:1]
                    figr_export, axr_export = plt.subplots(figsize=(3, 3), subplot_kw=dict(polar=True))
                    axr_export.plot(angles, values, color=PALETTE[1], linewidth=2)
                    axr_export.fill(angles, values, color=PALETTE[1], alpha=0.25)
                    axr_export.set_xticks(angles[:-1])
                    axr_export.set_xticklabels(labels)
                    axr_export.set_yticklabels([])
                    axr_export.set_title("Biomarker Fingerprint")
                except Exception:
                    figr_export = None

                # create doc
                doc = Document()
                doc.add_heading('Voice Analysis Visualizations', level=1)

                # save each figure to temporary file and add to doc
                tmp_files = []
                try:
                    for fig, title, width_inches in [
                        (figb_export, 'Behavioral Biomarkers', 5),
                        (figl_export, 'Language Biomarkers', 5),
                        (figr_export if 'figr_export' in locals() and figr_export is not None else None, 'Biomarker Fingerprint', 4)
                    ]:
                        if fig is None:
                            continue
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmpf:
                            fig.savefig(tmpf.name, bbox_inches='tight')
                            tmp_files.append((tmpf.name, title, width_inches))

                    for path, title, w in tmp_files:
                        doc.add_heading(title, level=2)
                        doc.add_picture(path, width=Inches(w))

                finally:
                    # cleanup temp images later (leave until process ends)
                    pass

                # add transcript and report
                doc.add_heading('Transcript', level=2)
                doc.add_paragraph(transcript)

                doc.add_heading('Report (JSON)', level=2)
                doc.add_paragraph(json.dumps(report, indent=2))

                out = io.BytesIO()
                doc.save(out)
                out.seek(0)

                st.download_button('Download .docx', out.getvalue(), file_name='voice_analysis.docx', mime='application/vnd.openxmlformats-officedocument.wordprocessingml.document')

            except Exception as e:
                st.error(f"Could not create document: {e}")
else:
    st.info("Upload an audio file to begin analysis.")
