def generate_clinical_summary(report, language_markers):
    summary = []
    summary.append("Speech shows expressive vocal patterns." if report["pitch_variability"] >= 30 else "Speech shows reduced pitch variability.")
    summary.append("Vocal energy fluctuates." if report["energy_variability"] >= 0.005 else "Vocal energy remains stable.")
    summary.append("Speech fluency is consistent." if report["pause_ratio"] <= 0.35 else "Higher pause ratio may indicate hesitation.")
    summary.append("Emotional tone varies." if report["emotion_variability_index"] > 0.5 else "Emotional tone remains stable.")
    summary.append("Language tone is mildly positive." if language_markers["sentiment_polarity"] > 0.2 else "Language tone is neutral.")
    return " ".join(summary)
