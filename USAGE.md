# Usage Guide

Complete usage instructions for the Voice Analysis System.

## 🚀 Quick Start

### 1. Prepare Your Audio File

Place your audio file in the `audio/` directory:

```
voiceAnalyzer/
├── audio/
│   └── your_recording.mp3
├── main.py
└── ...
```

### 2. Update main.py

Edit the `AUDIO_PATH` variable in `main.py`:

```python
AUDIO_PATH = "./audio/your_recording.mp3"
```

### 3. Run the Analysis

```bash
python main.py
```

### 4. View Results

Results are saved in four files:
- `clinical_summary.txt` - Human-readable report
- `voice_biomarker_report.json` - Detailed metrics
- `emotion_timeline.json` - Emotion progression
- `transcript.txt` - Speech transcription

---

## 📊 Using the Web Dashboard

### Start the Dashboard

```bash
streamlit run app.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

### Dashboard Features

#### Clinical Summary Section
- Displays the generated clinical report
- Formatted for clinician review
- Includes emotional status and recommendations

#### Voice Biomarkers Section
- **Pitch Variability**: How much pitch changes during speech
- **Energy Variability**: Power fluctuations (0-100 scale)
- **Pause Ratio**: Frequency of pauses relative to speech

#### Language Biomarkers Section
- **Sentiment Polarity**: Positive vs negative word balance (-1 to +1)
- **Self References**: Count of self-referential words (I, me, my)
- **Sentence Variability**: Variation in sentence lengths

#### Emotion Timeline
- Line chart showing emotion progression
- Emotions encoded numerically for visualization
- Hover for time at each datapoint

#### Transcript Section
- Full conversation text
- Editable text area
- Easy copy-paste functionality

---

## 🔧 Python API Usage

### Basic Pipeline

```python
import json
import whisper
from audio_processing import AudioProcessor
from voice_biomarkers import VoiceBiomarkers
from language_analysis import LanguageAnalyzer
from summary_generator import SummaryGenerator

# Step 1: Load and process audio
processor = AudioProcessor(sr=22050)
audio, sr = processor.load_audio("audio/speech.mp3")

# Step 2: Extract voice biomarkers
analyzer = VoiceBiomarkers()
biomarker_report = analyzer.generate_biomarker_report(audio, sr)

# Step 3: Perform speech-to-text
whisper_model = whisper.load_model("base")
transcript = whisper_model.transcribe("audio/speech.mp3")["text"]

# Step 4: Analyze language
language_analyzer = LanguageAnalyzer()
language_analysis = language_analyzer.analyze_text(transcript)

# Step 5: Generate summary
generator = SummaryGenerator()
summary = generator.generate_clinical_summary(biomarker_report)

print(summary)
```

### Audio Processing Only

```python
from audio_processing import AudioProcessor

processor = AudioProcessor()
audio, sr = processor.load_audio("audio/speech.mp3")

# Extract MFCC features
mfcc = processor.extract_mfcc(audio, sr)
print(f"MFCC shape: {mfcc.shape}")

# Get spectral features
spectral = processor.extract_spectral_features(audio, sr)
print(f"Spectral centroid: {spectral['spectral_centroid']} Hz")

# Extract chromagram
chroma = processor.extract_chromagram(audio, sr)
print(f"Chromagram shape: {chroma.shape}")
```

### Voice Biomarker Analysis

```python
from voice_biomarkers import VoiceBiomarkers

analyzer = VoiceBiomarkers()

# Extract individual biomarker types
pitch = analyzer.extract_pitch_features(audio, sr)
energy = analyzer.extract_energy_features(audio, sr)
temporal = analyzer.extract_temporal_features(audio, sr)

print(f"Mean Pitch: {pitch['mean_pitch']} Hz")
print(f"Energy Level: {energy['rms_energy']}")
print(f"Speech Duration: {temporal['duration']}s")
print(f"Pauses Detected: {temporal['pause_count']}")

# Classify emotion
biomarkers = {
    'pitch': pitch,
    'energy': energy,
    'temporal': temporal
}
emotions = analyzer.classify_emotion(biomarkers)
for emotion, score in emotions.items():
    print(f"{emotion}: {score:.2%}")

# Analyze mental health
mh_indicators = analyzer.analyze_mental_health_indicators(biomarkers)
print(f"Stress Level: {mh_indicators['stress_level']:.1f}%")
print(f"Anxiety Level: {mh_indicators['anxiety_level']:.1f}%")
```

### Language Analysis

```python
from language_analysis import LanguageAnalyzer

analyzer = LanguageAnalyzer()
text = "I feel very happy about this wonderful opportunity!"

# Get basic linguistic features
features = analyzer.extract_linguistic_features(text)
print(f"Word count: {features['word_count']}")
print(f"Vocabulary richness: {features['vocabulary_richness']:.2%}")

# Sentiment analysis
sentiment = analyzer.analyze_sentiment(text)
print(f"Sentiment: {sentiment['dominant_sentiment']}")
print(f"Score: {sentiment['sentiment_score']:.2f}")

# Cognitive patterns
cognitive = analyzer.analyze_cognitive_patterns(text)
print(f"Self-focus: {cognitive['self_focus']:.2%}")

# Extract keywords
keywords = analyzer.extract_keywords(text, top_n=5)
for word, freq in keywords:
    print(f"{word}: {freq}")

# Complete analysis
full_analysis = analyzer.analyze_text(text)
```

### Report Generation

```python
from summary_generator import SummaryGenerator
import json

generator = SummaryGenerator()

# Generate clinical summary
summary_text = generator.generate_clinical_summary(analysis_data)
generator.export_summary(summary_text, "clinical_summary.txt")

# Generate JSON report
json_report = generator.generate_json_report(analysis_data)
with open("report.json", "w") as f:
    json.dump(json_report, f, indent=2)

# Generate emotion timeline
timeline = generator.generate_emotion_timeline(analysis_events)
with open("timeline.json", "w") as f:
    json.dump(timeline, f, indent=2)

# Compare baseline vs current
comparison = generator.generate_comparison_report(baseline, current)
print(f"Stress change: {comparison['metrics']['stress']['change']:.1f}%")
```

---

## 📈 Advanced Usage

### Custom Configuration

Modify thresholds in `voice_biomarkers.py`:

```python
analyzer = VoiceBiomarkers()
analyzer.emotion_thresholds = {
    'pitch_variation': 0.6,  # Increased sensitivity
    'energy_level': 0.7,
    'speech_rate': 0.5
}
```

### Batch Processing

Process multiple files:

```python
import os
from pathlib import Path

audio_dir = Path("audio")
for audio_file in audio_dir.glob("*.mp3"):
    print(f"Processing {audio_file.name}...")
    audio, sr = processor.load_audio(str(audio_file))
    
    # Perform analysis
    report = analyzer.generate_biomarker_report(audio, sr)
    
    # Save results
    output_name = audio_file.stem
    json.dump(report, open(f"outputs/{output_name}_report.json", "w"))
```

### Real-time Analysis

```python
import sounddevice as sd
import numpy as np

# Record audio in real-time
duration = 10  # seconds
sr = 22050
audio = sd.rec(int(duration * sr), samplerate=sr, channels=1)
sd.wait()

# Process
features = processor.extract_mfcc(audio.flatten(), sr)
```

### Integration with External Systems

```python
# Save to database
import pickle

with open("analysis_results.pkl", "wb") as f:
    pickle.dump(analysis_data, f)

# Send to API
import requests

response = requests.post(
    "https://api.example.com/analysis",
    json=analysis_data
)
```

---

## 🎨 Customizing the Dashboard

Edit `app.py` to customize the Streamlit interface:

```python
# Change page title
st.set_page_config(
    page_title="Custom Title",
    page_icon="🎤",
    layout="wide"
)

# Add custom sections
st.header("📋 Custom Section")
st.write("Your content here")

# Customize metrics
st.metric("Custom Metric", value, delta=change)
```

---

## 📊 Understanding Output Files

### clinical_summary.txt

Human-readable report:
```
============================================================
CLINICAL VOICE ANALYSIS SUMMARY
============================================================

EMOTIONAL STATUS:
  - Dominant Emotion: Happy

VOICE BIOMARKERS:
  - Energy Level: 45.32
  - Speech Rate: 12.50s

MENTAL HEALTH INDICATORS:
  - Stress Level: 25.0%
  - Anxiety Level: 15.0%
  ...
```

### voice_biomarker_report.json

```json
{
  "dominant_emotion_label": "happy",
  "emotion_confidence": 0.85,
  "pitch_variability": 0.52,
  "energy_variability": 0.48,
  "pause_ratio": 0.12,
  "sentiment_polarity": 0.75,
  "self_reference_count": 5,
  "sentence_length_variability": 8.3
}
```

### emotion_timeline.json

```json
[
  {
    "start_sec": 0.0,
    "end_sec": 2.0,
    "emotion": "neutral",
    "confidence": 0.65
  },
  {
    "start_sec": 2.0,
    "end_sec": 4.5,
    "emotion": "happy",
    "confidence": 0.78
  }
]
```

### transcript.txt

Plain text transcription of the audio:
```
This is the transcribed text from the audio file.
It contains everything the speaker said.
```

---

## 🔍 Interpreting Results

### Emotion Scores

- **0.7-1.0**: Strong presence of emotion
- **0.4-0.7**: Moderate presence
- **0.0-0.4**: Weak or absent

### Mental Health Indicators (0-100%)

- **Stress Level**: 0-30% = Low, 30-70% = Moderate, 70-100% = High
- **Anxiety Level**: Similar scale
- **Fatigue Level**: 0-30% = Alert, 30-70% = Normal, 70-100% = Fatigued
- **Engagement Level**: Higher is better

### Sentiment Score (-1 to +1)

- **+0.5 to +1.0**: Positive sentiment
- **-0.5 to 0.0**: Negative sentiment
- **-0.5 to +0.5**: Neutral sentiment

---

## ⚠️ Important Notes

1. **Not a Diagnostic Tool**: Results should be reviewed by qualified professionals
2. **Privacy**: Store analysis data securely
3. **Audio Quality**: Best results with clear, high-quality audio
4. **Accuracy**: varies based on accent, language, background noise
5. **Reproducibility**: Results may vary with different Whisper models

---

## 🆘 Troubleshooting

### Issue: "FileNotFoundError: audio file not found"
**Solution**: Check audio file path and ensure file exists

### Issue: Slow processing
**Solution**: 
- Reduce audio sample rate: `AudioProcessor(sr=16000)`
- Process shorter files first

### Issue: Inaccurate transcription
**Solution**:
- Use higher quality Whisper model: `whisper.load_model("small")`
- Ensure clear audio with minimal background noise

### Issue: Streamlit dashboard won't start
**Solution**:
```bash
streamlit run app.py --server.port=8502
```

---

## 📚 Examples

See the `examples/` directory for complete working examples:
- `basic_analysis.py`: Simple pipeline example
- `batch_processing.py`: Process multiple files
- `custom_analysis.py`: Advanced configuration
- `dashboard_customization.py`: Custom UI examples

---

**Happy analyzing!** For more help, see [API.md](API.md) and [README.md](README.md)
