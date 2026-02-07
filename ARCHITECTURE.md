# Architecture Documentation

Detailed architecture and design of the Voice Analysis System.

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Voice Analysis System                   │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  ┌──────────────────────────────────────────────────┐   │
│  │              Input Layer                         │   │
│  │  - Audio Files (.mp3, .wav, etc.)              │   │
│  │  - Streaming Audio (optional)                  │   │
│  └──────────┬───────────────────────────────────────┘   │
│             │                                             │
│  ┌──────────▼───────────────────────────────────────┐   │
│  │        Audio Processing Module                   │   │
│  │  - Load & Preprocess                            │   │
│  │  - Feature Extraction (MFCC, Spectral)         │   │
│  │  - Time-Domain Analysis                         │   │
│  └──┬─────────────────────────────────────────┬────┘   │
│     │                                           │         │
│  ┌──▼──────────────────┐  ┌──────────────────▼──┐      │
│  │ Voice Biomarkers    │  │ Language Analysis   │      │
│  │ - Pitch Analysis    │  │ - Sentiment         │      │
│  │ - Energy Features   │  │ - Cognitive Pattern │      │
│  │ - Temporal Features │  │ - Complexity        │      │
│  │ - Emotion Classify  │  │ - Keywords          │      │
│  │ - Mental Health     │  └─────────┬───────────┘      │
│  └──┬──────────────────┘            │                   │
│     │                                │                   │
│     └──────────────┬─────────────────┘                   │
│                    │                                     │
│  ┌─────────────────▼──────────────────┐                │
│  │   Summary Generator Module         │                │
│  │  - Clinical Summary                │                │
│  │  - JSON Report                     │                │
│  │  - Emotion Timeline                │                │
│  │  - Comparison Analysis             │                │
│  └────────────────┬─────────────────┘                 │
│                   │                                    │
│  ┌────────────────▼──────────────────┐               │
│  │       Output Layer                 │               │
│  │  - clinical_summary.txt            │               │
│  │  - voice_biomarker_report.json     │               │
│  │  - emotion_timeline.json           │               │
│  │  - transcript.txt                  │               │
│  └────────────────────────────────────┘               │
│                                                         │
│  ┌────────────────────────────────────┐               │
│  │    Web Dashboard (Streamlit)       │               │
│  │  - Visualization                   │               │
│  │  - Interactive Reports             │               │
│  │  - Real-time Display               │               │
│  └────────────────────────────────────┘               │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 📦 Module Structure

### 1. Audio Processing Module (`audio_processing.py`)

**Responsibility**: Handle all audio file operations and signal processing

**Components**:
```
AudioProcessor
├── load_audio()              # Load from disk
├── extract_mfcc()            # Mel-Frequency Cepstral Coefficients
├── extract_spectral_features() # Frequency analysis
├── extract_chromagram()      # Pitch class analysis
└── process_audio_file()      # Complete pipeline
```

**Dependencies**:
- librosa: Audio analysis
- numpy: Numerical operations
- soundfile: Audio I/O

**Data Flow**:
```
Audio File → Load → Preprocessing → Feature Extraction → Feature Dictionary
```

---

### 2. Voice Biomarkers Module (`voice_biomarkers.py`)

**Responsibility**: Extract psychological and physiological markers from voice

**Components**:
```
VoiceBiomarkers
├── extract_pitch_features()             # Pitch analysis
├── extract_energy_features()            # Energy patterns
├── extract_temporal_features()          # Timing patterns
├── classify_emotion()                   # 6-class emotion detection
├── analyze_mental_health_indicators()  # Health scoring
└── generate_biomarker_report()         # Comprehensive report
```

**Key Concepts**:

#### Emotion Classification
- 6 emotion categories: Happy, Sad, Angry, Neutral, Anxious, Calm
- Score range: 0 (absent) to 1 (strong)
- Based on pitch variation, energy, speech rate

#### Mental Health Indicators
- **Stress Level**: 0-100%, derived from energy and variation
- **Anxiety Level**: 0-100%, based on pause frequency
- **Fatigue Level**: 0-100%, inverse of energy
- **Engagement**: 0-100%, cognitive engagement measure

**Data Structure**:
```python
{
    'biomarkers': {
        'pitch': {...},
        'energy': {...},
        'temporal': {...}
    },
    'emotions': {
        'HAPPY': 0.75,
        'SAD': 0.10,
        ...
    },
    'mental_health_indicators': {
        'stress_level': 35.5,
        'anxiety_level': 20.2,
        ...
    }
}
```

---

### 3. Language Analysis Module (`language_analysis.py`)

**Responsibility**: Analyze linguistic patterns and psychological indicators

**Components**:
```
LanguageAnalyzer
├── tokenize()                       # Word tokenization
├── extract_linguistic_features()   # Quantitative metrics
├── analyze_sentiment()             # Sentiment analysis
├── analyze_cognitive_patterns()    # Self-reference, engagement
├── extract_keywords()              # Term frequency analysis
├── detect_repeat_patterns()        # Repetition analysis
├── extract_linguistic_complexity() # Grade level, syntax
└── analyze_text()                  # Full pipeline
```

**Linguistic Features Extracted**:

| Feature | Description | Range |
|---------|-------------|-------|
| Word Count | Total number of words | 0-∞ |
| Vocabulary Richness | Unique words / total words | 0-1 |
| Avg Sentence Length | Words per sentence | 0-∞ |
| Sentiment Score | Negative to positive | -1 to +1 |
| Self-Focus | Pronoun usage ratio | 0-1 |
| Cognitive Engagement | Cognitive words ratio | 0-1 |
| Grade Level | Flesch-Kincaid estimate | 0-16 |

**Word Categories**:
```python
positive_words = {'good', 'great', 'excellent', 'happy', ...}
negative_words = {'bad', 'terrible', 'sad', 'hate', ...}
cognitive_words = {'think', 'believe', 'know', 'understand', ...}
```

---

### 4. Summary Generator Module (`summary_generator.py`)

**Responsibility**: Generate reports and summaries from analysis data

**Components**:
```
SummaryGenerator
├── generate_clinical_summary()      # Text report
├── generate_json_report()           # Structured data
├── generate_emotion_timeline()      # Time series
├── generate_comparison_report()     # Baseline comparison
└── export_summary()                 # File I/O
```

**Report Sections**:
1. **Clinical Summary**: Formatted text for professionals
2. **Emotional Status**: Detected emotions and confidence
3. **Voice Biomarkers**: Pitch, energy, temporal metrics
4. **Mental Health Indicators**: Stress, anxiety, fatigue scores
5. **Linguistic Analysis**: Language patterns and complexity
6. **Clinical Observations**: Interpreted findings
7. **Recommendations**: Suggested actions

---

## 🔄 Data Flow Diagram

```
┌─────────────┐
│ Audio File  │
└──────┬──────┘
       │
       ▼
┌──────────────────────────────┐
│  Audio Processing            │
│  - Load: audio.mp3           │
│  - Resample: 22050 Hz        │
│  - Extract: MFCC, Spectral   │
└──────┬───────────────────────┘
       │
       ├──────────────────┬──────────────────┐
       │                  │                  │
       ▼                  ▼                  ▼
   Audio Array      Features Dict      Spectral Data
       │                  │                  │
       │                  └──────┬───────────┘
       │                         │
       ├─────────────────────────┼──────────────┐
       │                         │              │
       ▼                         ▼              ▼
Voice Biomarkers      Language Analysis   Speech-to-Text
  (Whisper)            - Tokenize         (Transcription)
  - Emotion            - Sentiment             │
  - Stress             - Keywords              │
  - Pitch              - Patterns              │
       │                         │              │
       └──────────┬──────────────┴──────┬───────┘
                  │                     │
                  ▼                     ▼
           Combined Report         Language Features
                  │                     │
                  └──────────┬──────────┘
                             │
                             ▼
                   Summary Generator
                             │
        ┌────────────┬────────┼────────┬──────────┐
        │            │        │        │          │
        ▼            ▼        ▼        ▼          ▼
    Clinical       JSON      JSON     Timeline  Exported
    Summary       Report    Database   Data      Files
```

---

## 🔌 Integration Points

### Input Interfaces
1. **File-based**: Audio files (mp3, wav, etc.)
2. **Stream-based**: Real-time audio input
3. **API-based**: REST endpoints (future)

### Output Interfaces
1. **File System**: JSON, TXT files
2. **Web Dashboard**: Streamlit UI
3. **Database**: Optional persistence
4. **API**: REST endpoint responses

---

## 🏥 Clinical Decision Support Flow

```
Voice Analysis
    │
    ├─→ Emotional Status
    │   └─→ Emotion classification
    │       └─→ Therapeutic approach recommendation
    │
    ├─→ Mental Health Indicators
    │   ├─→ Stress Level
    │   │   └─→ If >70%: Stress management referral
    │   ├─→ Anxiety Level
    │   │   └─→ If >60%: Anxiety intervention
    │   └─→ Engagement Level
    │       └─→ Treatment compliance assessment
    │
    ├─→ Linguistic Patterns
    │   ├─→ Self-focus
    │   │   └─→ Depression risk assessment
    │   ├─→ Sentiment
    │   │   └─→ Mood tracking
    │   └─→ Cognitive complexity
    │       └─→ Cognitive functional status
    │
    └─→ Clinical Recommendation
        └─→ Treatment plan adjustment
```

---

## 🧮 Algorithms & Methods

### Emotion Detection Algorithm

```
emotion_scores = {}
for each emotion in [HAPPY, SAD, ANGRY, NEUTRAL, ANXIOUS, CALM]:
    score = 0
    
    if emotion == HAPPY:
        if energy > HIGH and pitch_variation > THRESHOLD:
            score = 0.7 + additional_factors
    elif emotion == SAD:
        if energy < LOW:
            score = 0.7
    elif emotion == ANGRY:
        if energy > VERY_HIGH and pitch_variation > HIGH:
            score = 0.7
    # ... more conditions
    
    emotion_scores[emotion] = normalize(score)

return emotion_scores
```

### Mental Health Stress Calculation

```
stress_level = (
    (energy_level / max_energy) * 100 * 0.5 +  # Energy contributes 50%
    (energy_variation / max_variation) * 100 * 0.3 +  # Variation 30%
    (pause_count / expected_pauses) * 100 * 0.2  # Pauses 20%
)
stress_level = clamp(stress_level, 0, 100)
```

---

## 📊 Performance Characteristics

### Time Complexity
- Audio loading: O(n) where n = audio samples
- MFCC extraction: O(n log n) due to FFT
- Emotion classification: O(1)
- Language analysis: O(m) where m = words

### Space Complexity
- Audio buffer: O(n)
- Feature matrices: O(f × t) where f = features, t = time frames
- Report: O(1) (constant size)

### Processing Times (per minute of audio)
- Audio loading: ~100ms
- Feature extraction: ~200ms
- Emotion detection: ~50ms
- Language analysis: ~100ms
- Report generation: ~50ms
- **Total: ~500ms per minute**

---

## 🔐 Security Considerations

### Data Protection
1. **Local Processing**: No cloud transmission
2. **Encryption**: Optional for stored data
3. **Access Control**: File-level permissions
4. **Audit Trail**: Optional logging

### Privacy Safeguards
1. **HIPAA Compliance**: Implement BAA if needed
2. **GDPR Compliance**: Data deletion policies
3. **Encryption**: AES-256 for sensitive data
4. **Access Logging**: Who accessed what, when

---

## 🧪 Testing Architecture

### Unit Tests
- Module-level testing
- Input validation
- Output format verification

### Integration Tests
- Pipeline flow testing
- File I/O operations
- Cross-module data passing

### Functional Tests
- End-to-end analysis
- Report generation accuracy
- Dashboard rendering

---

## 🚀 Scalability Considerations

### Horizontal Scaling
- Process multiple files in parallel
- Distributed audio processing (future)
- Batch processing queue

### Vertical Scaling
- Increase compute resources
- Optimize algorithms
- Cache frequent operations

### Database Integration (Future)
```python
# Store analysis results
database → analysis_cache
         ├─ voice_biomarkers
         ├─ emotions
         ├─ mental_health_scores
         └─ linguistic_features
```

---

## 🔄 Extensibility Points

### Add New Emotion Classes
```python
class VoiceBiomarkers:
    def add_emotion(self, emotion_name, detection_logic):
        self.emotions[emotion_name] = detection_logic
```

### Add New Linguistic Features
```python
class LanguageAnalyzer:
    def add_feature(self, feature_name, extraction_func):
        self.custom_features[feature_name] = extraction_func
```

### Add New Report Formats
```python
class SummaryGenerator:
    def add_report_format(self, format_name, formatter):
        self.formatters[format_name] = formatter
```

---

## 📈 Future Architecture Enhancements

1. **ML Model Integration**
   - Neural network-based emotion detection
   - LSTM for temporal pattern analysis
   - Transformer for language understanding

2. **Real-time Processing**
   - Streaming audio analysis
   - Live dashboard updates
   - Immediate intervention alerts

3. **Multi-modal Analysis**
   - Video/facial expression analysis
   - Multimodal fusion algorithms
   - Cross-modal consistency checking

4. **Advanced Clinical Features**
   - Longitudinal trend analysis
   - Predictive modeling
   - Risk stratification
   - Treatment outcome prediction

---

## 🎯 Design Principles

1. **Modularity**: Independent, replaceable components
2. **Clarity**: Clear interfaces and documentation
3. **Extensibility**: Easy to add new features
4. **Robustness**: Error handling and validation
5. **Performance**: Optimized for real-world use
6. **Privacy**: Data protection by design
7. **Usability**: Simple for end-users

---

**Last Updated**: February 2026
