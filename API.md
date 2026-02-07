# API Documentation

Complete API reference for all modules in the voice analysis system.

## Table of Contents
- [audio_processing](#audio_processing)
- [voice_biomarkers](#voice_biomarkers)
- [language_analysis](#language_analysis)
- [summary_generator](#summary_generator)

---

## audio_processing

Audio file loading, preprocessing, and feature extraction module.

### AudioProcessor

```python
class AudioProcessor:
    """Process and extract features from audio files"""
```

#### Constructor

```python
AudioProcessor(sr=22050)
```

**Parameters:**
- `sr` (int): Sample rate for audio processing. Default: 22050 Hz

#### Methods

##### load_audio()

```python
load_audio(audio_path)
```

Load an audio file from disk.

**Parameters:**
- `audio_path` (str): Path to the audio file

**Returns:**
- `tuple`: (audio_data, sample_rate) - Audio time series and sample rate
- Returns `(None, None)` if loading fails

**Example:**
```python
processor = AudioProcessor()
audio, sr = processor.load_audio("speech.mp3")
```

##### extract_mfcc()

```python
extract_mfcc(audio, sr)
```

Extract MFCC (Mel-Frequency Cepstral Coefficients) features.

**Parameters:**
- `audio`: Audio time series array
- `sr` (int): Sample rate

**Returns:**
- `ndarray`: MFCC feature matrix (13 coefficients by default)

**Example:**
```python
mfcc = processor.extract_mfcc(audio, sr)
print(mfcc.shape)  # (13, time_frames)
```

##### extract_spectral_features()

```python
extract_spectral_features(audio, sr)
```

Extract spectral characteristics from audio.

**Parameters:**
- `audio`: Audio time series array
- `sr` (int): Sample rate

**Returns:**
- `dict`: Dictionary with keys:
  - `spectral_centroid` (float): Center of mass of spectrum
  - `spectral_rolloff` (float): Frequency below 85% of energy
  - `zero_crossing_rate` (float): Rate of sign changes

**Example:**
```python
spectral = processor.extract_spectral_features(audio, sr)
print(f"Centroid: {spectral['spectral_centroid']}")
```

##### extract_chromagram()

```python
extract_chromagram(audio, sr)
```

Extract chromagram features (pitch class distribution).

**Parameters:**
- `audio`: Audio time series array
- `sr` (int): Sample rate

**Returns:**
- `ndarray`: Chromagram matrix (12 pitch classes by time)

**Example:**
```python
chroma = processor.extract_chromagram(audio, sr)
```

##### process_audio_file()

```python
process_audio_file(audio_path)
```

Complete audio processing pipeline.

**Parameters:**
- `audio_path` (str): Path to audio file

**Returns:**
- `dict`: Dictionary containing:
  - `duration` (float): Audio duration in seconds
  - `mfcc` (ndarray): MFCC features
  - `spectral` (dict): Spectral features
  - `chromagram` (ndarray): Chromagram features

**Example:**
```python
features = processor.process_audio_file("speech.mp3")
print(f"Duration: {features['duration']}s")
```

---

## voice_biomarkers

Voice biomarker extraction and emotion analysis module.

### VoiceBiomarkers

```python
class VoiceBiomarkers:
    """Extract and analyze voice biomarkers from audio features"""
```

#### Constructor

```python
VoiceBiomarkers()
```

#### Methods

##### extract_pitch_features()

```python
extract_pitch_features(audio, sr)
```

Extract pitch-based characteristics.

**Parameters:**
- `audio`: Audio time series array
- `sr` (int): Sample rate

**Returns:**
- `dict`: Dictionary with keys:
  - `mean_pitch` (float): Average pitch in Hz
  - `pitch_variation` (float): Standard deviation of pitch (0-1)
  - `vibrato_rate` (float): Vibrato frequency in Hz

**Example:**
```python
analyzer = VoiceBiomarkers()
pitch = analyzer.extract_pitch_features(audio, sr)
print(f"Mean pitch: {pitch['mean_pitch']} Hz")
```

##### extract_energy_features()

```python
extract_energy_features(audio, sr)
```

Extract energy-based features.

**Parameters:**
- `audio`: Audio time series array
- `sr` (int): Sample rate

**Returns:**
- `dict`: Dictionary with keys:
  - `rms_energy` (float): Root mean square energy
  - `energy_variation` (float): Standard deviation of energy
  - `loudness` (float): Perceived loudness (0-100)

**Example:**
```python
energy = analyzer.extract_energy_features(audio, sr)
print(f"RMS Energy: {energy['rms_energy']}")
```

##### extract_temporal_features()

```python
extract_temporal_features(audio, sr)
```

Extract timing and duration features.

**Parameters:**
- `audio`: Audio time series array
- `sr` (int): Sample rate

**Returns:**
- `dict`: Dictionary with keys:
  - `duration` (float): Total duration in seconds
  - `speech_rate` (float): Speaking rate
  - `pause_count` (int): Number of detected pauses

**Example:**
```python
temporal = analyzer.extract_temporal_features(audio, sr)
print(f"Pauses detected: {temporal['pause_count']}")
```

##### classify_emotion()

```python
classify_emotion(biomarkers)
```

Classify emotion based on voice biomarkers.

**Parameters:**
- `biomarkers` (dict): Output from `generate_biomarker_report()`

**Returns:**
- `dict`: Emotion scores (0-1) for:
  - `HAPPY`
  - `SAD`
  - `ANGRY`
  - `NEUTRAL`
  - `ANXIOUS`
  - `CALM`

**Example:**
```python
emotions = analyzer.classify_emotion(biomarkers)
dominant = max(emotions.items(), key=lambda x: x[1])
print(f"Dominant emotion: {dominant[0]} ({dominant[1]:.2%})")
```

##### analyze_mental_health_indicators()

```python
analyze_mental_health_indicators(biomarkers)
```

Analyze mental health metrics.

**Parameters:**
- `biomarkers` (dict): Output from `generate_biomarker_report()`

**Returns:**
- `dict`: Mental health scores (0-100) for:
  - `stress_level`
  - `anxiety_level`
  - `fatigue_level`
  - `engagement_level`

**Example:**
```python
mh = analyzer.analyze_mental_health_indicators(biomarkers)
print(f"Stress level: {mh['stress_level']:.1f}%")
```

##### generate_biomarker_report()

```python
generate_biomarker_report(audio, sr)
```

Generate comprehensive biomarker analysis.

**Parameters:**
- `audio`: Audio time series array
- `sr` (int): Sample rate

**Returns:**
- `dict`: Complete report containing:
  - `biomarkers`: Pitch, energy, temporal features
  - `emotions`: Emotion classification
  - `mental_health_indicators`: Health metrics

**Example:**
```python
report = analyzer.generate_biomarker_report(audio, sr)
```

---

## language_analysis

Linguistic pattern and sentiment analysis module.

### LanguageAnalyzer

```python
class LanguageAnalyzer:
    """Analyze language patterns and psychological indicators from text"""
```

#### Constructor

```python
LanguageAnalyzer()
```

#### Methods

##### tokenize()

```python
tokenize(text)
```

Convert text into word tokens.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `list`: List of lowercase word tokens

**Example:**
```python
analyzer = LanguageAnalyzer()
tokens = analyzer.tokenize("Hello world!")
# ['hello', 'world']
```

##### extract_linguistic_features()

```python
extract_linguistic_features(text)
```

Extract quantitative linguistic features.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `dict`: Dictionary with:
  - `word_count` (int)
  - `unique_words` (int)
  - `avg_word_length` (float)
  - `sentence_count` (int)
  - `avg_sentence_length` (float)
  - `vocabulary_richness` (float): 0-1 ratio

**Example:**
```python
features = analyzer.extract_linguistic_features("Sample text here.")
print(f"Word count: {features['word_count']}")
```

##### analyze_sentiment()

```python
analyze_sentiment(text)
```

Perform sentiment analysis.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `dict`: Dictionary with:
  - `positive_words` (int): Count of positive words
  - `negative_words` (int): Count of negative words
  - `sentiment_score` (float): -1 to +1
  - `dominant_sentiment` (str): 'positive', 'negative', or 'neutral'

**Example:**
```python
sentiment = analyzer.analyze_sentiment("I feel great!")
print(f"Sentiment: {sentiment['dominant_sentiment']}")
```

##### analyze_cognitive_patterns()

```python
analyze_cognitive_patterns(text)
```

Analyze cognitive engagement patterns.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `dict`: Dictionary with:
  - `cognitive_word_count` (int)
  - `personal_pronouns` (int)
  - `self_focus` (float): 0-1 ratio
  - `cognitive_engagement` (float): 0-1 ratio

**Example:**
```python
cognitive = analyzer.analyze_cognitive_patterns(text)
print(f"Self focus: {cognitive['self_focus']:.2%}")
```

##### extract_keywords()

```python
extract_keywords(text, top_n=10)
```

Extract most frequent keywords.

**Parameters:**
- `text` (str): Input text
- `top_n` (int): Number of keywords to return

**Returns:**
- `list`: List of (keyword, frequency) tuples

**Example:**
```python
keywords = analyzer.extract_keywords(text, top_n=5)
for word, freq in keywords:
    print(f"{word}: {freq} times")
```

##### analyze_text()

```python
analyze_text(text)
```

Comprehensive text analysis pipeline.

**Parameters:**
- `text` (str): Input text

**Returns:**
- `dict`: Complete analysis containing all features, sentiment, patterns, etc.

**Example:**
```python
analysis = analyzer.analyze_text("Sample text...")
```

---

## summary_generator

Report generation and summary module.

### SummaryGenerator

```python
class SummaryGenerator:
    """Generate comprehensive summaries from voice analysis"""
```

#### Constructor

```python
SummaryGenerator()
```

#### Methods

##### generate_clinical_summary()

```python
generate_clinical_summary(analysis_data)
```

Generate formatted clinical summary.

**Parameters:**
- `analysis_data` (dict): Complete analysis output

**Returns:**
- `str`: Formatted clinical report text

**Example:**
```python
generator = SummaryGenerator()
summary = generator.generate_clinical_summary(analysis_data)
print(summary)
```

##### generate_json_report()

```python
generate_json_report(analysis_data, output_path=None)
```

Generate JSON structured report.

**Parameters:**
- `analysis_data` (dict): Complete analysis output
- `output_path` (str, optional): Path to save JSON file

**Returns:**
- `dict`: JSON-serializable report dictionary

**Example:**
```python
report = generator.generate_json_report(analysis_data, "report.json")
```

##### generate_emotion_timeline()

```python
generate_emotion_timeline(analysis_events)
```

Generate emotion progression timeline.

**Parameters:**
- `analysis_events` (list): List of analysis data points over time

**Returns:**
- `dict`: Timeline data with events and summary

**Example:**
```python
timeline = generator.generate_emotion_timeline(events_list)
```

##### generate_comparison_report()

```python
generate_comparison_report(baseline_data, current_data)
```

Compare baseline vs. current analysis.

**Parameters:**
- `baseline_data` (dict): Initial/baseline analysis
- `current_data` (dict): Current analysis results

**Returns:**
- `dict`: Comparison metrics with trends

**Example:**
```python
comparison = generator.generate_comparison_report(baseline, current)
print(f"Stress change: {comparison['metrics']['stress']['change']}")
```

##### export_summary()

```python
export_summary(summary_text, output_path)
```

Save summary to file.

**Parameters:**
- `summary_text` (str): Summary text to save
- `output_path` (str): File path for output

**Returns:**
- `bool`: True if successful

**Example:**
```python
success = generator.export_summary(summary_text, "output.txt")
```

---

## Data Structure Reference

### Biomarkers Dictionary
```python
{
    'pitch': {
        'mean_pitch': float,
        'pitch_variation': float,
        'vibrato_rate': float
    },
    'energy': {
        'rms_energy': float,
        'energy_variation': float,
        'loudness': float
    },
    'temporal': {
        'duration': float,
        'speech_rate': float,
        'pause_count': int
    }
}
```

### Analysis Report
```python
{
    'biomarkers': {...},
    'emotions': {
        'HAPPY': float,
        'SAD': float,
        'ANGRY': float,
        'NEUTRAL': float,
        'ANXIOUS': float,
        'CALM': float
    },
    'mental_health_indicators': {
        'stress_level': float,
        'anxiety_level': float,
        'fatigue_level': float,
        'engagement_level': float
    }
}
```

---

## Error Handling

### Common Exceptions

```python
# File not found
try:
    audio, sr = processor.load_audio("nonexistent.mp3")
except FileNotFoundError:
    print("Audio file not found")

# Invalid audio format
try:
    audio, sr = processor.load_audio("file.txt")
except Exception as e:
    print(f"Error: {e}")
```

---

## Performance Considerations

- MFCC extraction: ~0.1-0.5s per minute of audio
- Emotion classification: ~0.05s
- Language analysis: ~0.01s per sentence
- Full pipeline: ~1-2s per minute of audio

---

**Last Updated**: February 2026
