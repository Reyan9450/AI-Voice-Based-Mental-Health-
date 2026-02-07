# Voice & Language Mental Health Support Analysis

A comprehensive voice analysis system that leverages audio processing, voice biomarkers, and linguistic analysis to provide mental health insights and clinical support.

## 🎯 Overview

This project analyzes voice recordings to extract psychological and behavioral indicators that can support mental health assessment. It combines:

- **Audio Processing**: Advanced signal processing for voice feature extraction
- **Voice Biomarkers**: Analysis of pitch, energy, and temporal patterns
- **Language Analysis**: Linguistic pattern detection and sentiment analysis
- **Clinical Summaries**: Automated generation of clinician-ready reports

## 📦 Project Structure

```
voiceAnalyzer/
├── main.py                      # Entry point for voice analysis pipeline
├── app.py                       # Streamlit web dashboard
├── audio_processing.py          # Audio feature extraction module
├── voice_biomarkers.py          # Voice biomarker analysis
├── language_analysis.py         # Linguistic analysis module
├── summary_generator.py         # Report generation module
├── audio/                       # Audio file storage
├── clinical_summary.txt         # Generated clinical report
├── voice_biomarker_report.json  # Voice analysis results
├── emotion_timeline.json        # Emotion progression over time
└── transcript.txt               # Speech-to-text transcript
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager
- Virtual environment (recommended)

### Installation

1. **Clone and navigate to the project:**
```bash
cd voiceAnalyzer
```

2. **Create a virtual environment:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Running the Analysis

**Option 1: Command Line Analysis**
```bash
python main.py
```

**Option 2: Web Dashboard**
```bash
streamlit run app.py
```

## 📋 Features

### Audio Processing
- Load and preprocess audio files
- Extract MFCC (Mel-Frequency Cepstral Coefficients)
- Compute spectral features (centroid, rolloff, zero-crossing rate)
- Generate chromagram analysis

### Voice Biomarkers
- **Pitch Analysis**: Mean pitch, pitch variation, vibrato rate
- **Energy Features**: RMS energy, energy variation, loudness
- **Temporal Features**: Speech rate, pause detection, duration
- **Emotion Classification**: Detect emotions from voice patterns
- **Mental Health Indicators**: Stress, anxiety, fatigue, engagement levels

### Language Analysis
- **Sentiment Analysis**: Positive/negative word detection
- **Linguistic Features**: Word count, vocabulary richness, sentence complexity
- **Cognitive Patterns**: Self-reference analysis, cognitive engagement
- **Keyword Extraction**: Identify key topics and themes
- **Linguistic Complexity**: Grade level assessment, syntactic complexity

### Clinical Summary Generation
- Automated report generation
- JSON formatted output for integration
- Emotion timeline visualization
- Comparison analysis (baseline vs. current)
- Personalized recommendations

## 📊 Output Files

### clinical_summary.txt
Human-readable clinical summary with:
- Emotional status assessment
- Voice biomarker analysis
- Mental health indicators
- Clinical observations
- Recommendations

### voice_biomarker_report.json
Structured data containing:
- Voice biomarkers (pitch, energy, temporal)
- Emotion classification scores
- Mental health indicator values
- Linguistic analysis results

### emotion_timeline.json
Timeline data showing:
- Emotion progression over time
- Confidence scores at each timepoint
- Mental health metric changes

### transcript.txt
Full speech-to-text transcription of the audio

## 🔧 Configuration

### Audio Processing Parameters
Edit `audio_processing.py`:
```python
processor = AudioProcessor(sr=22050)  # Sample rate in Hz
```

### Emotion Thresholds
Edit `voice_biomarkers.py`:
```python
self.emotion_thresholds = {
    'pitch_variation': 0.5,
    'energy_level': 0.6,
    'speech_rate': 0.55
}
```

## 📖 Module Documentation

### main.py
Main pipeline orchestrator that:
1. Loads audio file
2. Extracts voice features
3. Performs speech-to-text
4. Generates comprehensive report

### audio_processing.py
Handles all audio operations:
- Loading and preprocessing
- Feature extraction
- Signal processing

### voice_biomarkers.py
Analyzes voice characteristics:
- Extracts pitch, energy, temporal features
- Classifies emotions
- Assesses mental health indicators

### language_analysis.py
Processes transcribed text:
- Sentiment analysis
- Linguistic complexity
- Cognitive pattern detection

### summary_generator.py
Generates reports and visualizations:
- Clinical summaries
- JSON reports
- Timeline analysis
- Comparison reports

## 🎨 Web Dashboard

The Streamlit dashboard (`app.py`) provides:
- **Clinical Summary**: Formatted clinician report
- **Voice Biomarkers**: Visualization of pitch, energy, pause metrics
- **Language Biomarkers**: Sentiment, self-reference, sentence analysis
- **Emotion Timeline**: Visual progression of emotions
- **Transcript**: Full conversation text

## 📝 API Usage

### Audio Processing
```python
from audio_processing import AudioProcessor

processor = AudioProcessor()
audio, sr = processor.load_audio("audio.mp3")
mfcc = processor.extract_mfcc(audio, sr)
```

### Voice Biomarkers
```python
from voice_biomarkers import VoiceBiomarkers

analyzer = VoiceBiomarkers()
report = analyzer.generate_biomarker_report(audio, sr)
emotions = analyzer.classify_emotion(report['biomarkers'])
```

### Language Analysis
```python
from language_analysis import LanguageAnalyzer

nlp = LanguageAnalyzer()
analysis = nlp.analyze_text("Sample text here")
sentiment = analysis['sentiment']
```

### Summary Generation
```python
from summary_generator import SummaryGenerator

generator = SummaryGenerator()
summary = generator.generate_clinical_summary(analysis_data)
generator.export_summary(summary, "output.txt")
```

## 📊 Emotion Categories

The system detects the following emotions:
- 😊 Happy
- 😢 Sad
- 😠 Angry
- 😐 Neutral
- 😰 Anxious
- 😌 Calm

## 🏥 Mental Health Indicators

Analyzed metrics:
- **Stress Level**: Based on energy and variation patterns (0-100%)
- **Anxiety Level**: Derived from pause frequency and hesitations (0-100%)
- **Fatigue Level**: Inverse correlation with energy (0-100%)
- **Engagement Level**: Based on coherence and cognitive engagement (0-100%)

## ⚠️ Disclaimers

⚠️ **Important**: This tool is designed to support clinicians and is NOT a diagnostic instrument. Results should be:
- Reviewed by qualified mental health professionals
- Used in conjunction with clinical assessment
- Never used as sole basis for diagnosis or treatment

## 🔐 Privacy & Security

- Process audio locally; no cloud uploads
- Generated reports stored locally
- Implement appropriate data protection measures
- Comply with HIPAA/GDPR requirements for healthcare data

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch
3. Submit pull request with documentation

## 📄 License

[Add your license here]

## 📧 Contact & Support

For questions or issues, please reach out to [contact information]

## 🔗 References

- Librosa: Audio analysis library
- OpenAI Whisper: Speech-to-text
- Streamlit: Web framework
- NumPy/SciPy: Scientific computing

---

**Version**: 1.0  
**Last Updated**: February 2026
