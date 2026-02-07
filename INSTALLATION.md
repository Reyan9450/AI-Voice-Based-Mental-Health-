# Installation Guide

Complete setup instructions for the Voice & Language Mental Health Analysis system.

## 📋 Prerequisites

- **Python**: 3.8 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: 2GB for dependencies and audio files

## 🔧 Step-by-Step Installation

### 1. Clone or Download the Project

```bash
# Navigate to your desired directory
cd path/to/your/workspace

# If cloning from git
git clone <repository-url>
cd voiceAnalyzer
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Create a `requirements.txt` file with the following packages:

```
librosa==0.10.0
soundfile==0.12.1
numpy==1.24.3
scipy==1.11.1
pandas==2.0.3
scikit-learn==1.3.0
openai-whisper==20230314
streamlit==1.28.1
matplotlib==3.7.2
seaborn==0.12.2
```

Then install:
```bash
pip install -r requirements.txt
```

### 4. Verify Installation

Check that dependencies are installed:
```bash
pip list
```

Test imports:
```bash
python -c "import librosa; import whisper; import streamlit; print('All imports successful!')"
```

## 🔧 Optional Dependencies

### For Advanced Audio Processing
```bash
pip install sounddevice==0.4.6  # Real-time audio recording
pip install pydub==0.25.1        # Audio format conversion
```

### For Machine Learning Enhancements
```bash
pip install tensorflow==2.13.0
pip install torch==2.0.1
```

### For Database Integration
```bash
pip install sqlalchemy==2.0.20
pip install psycopg2-binary==2.9.7
```

## 🌐 Virtual Environment Setup with Conda

If you prefer Conda:

```bash
# Create environment
conda create -n voice-analysis python=3.10

# Activate environment
conda activate voice-analysis

# Install dependencies
pip install -r requirements.txt
```

## 📁 Directory Setup

Create necessary directories:

```bash
# Create audio directory for input files
mkdir audio

# Create outputs directory
mkdir outputs

# Create logs directory (optional)
mkdir logs
```

## 🔍 Troubleshooting Installation

### Issue: "Python not found"
**Solution**: 
- Ensure Python is installed and added to PATH
- Use `python3` instead of `python` on macOS/Linux
- Verify: `python --version`

### Issue: Virtual environment activation fails
**Solution**:
```bash
# Windows - try PowerShell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Or use Command Prompt
cmd
.\venv\Scripts\activate.bat
```

### Issue: "No module named 'librosa'"
**Solution**:
```bash
# Ensure venv is activated
pip install librosa --upgrade

# Or reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: Whisper download fails
**Solution**:
```bash
# Download model manually
python -c "import whisper; whisper.load_model('base')"

# Wait for download to complete
```

### Issue: Memory error during processing
**Solution**:
- Increase available RAM
- Reduce audio sample rate in `audio_processing.py`
- Process shorter audio files

## 🧪 Verification Tests

### Test 1: Audio Processing
```bash
python -c "
from audio_processing import AudioProcessor
ap = AudioProcessor()
print('AudioProcessor loaded successfully')
"
```

### Test 2: Voice Biomarkers
```bash
python -c "
from voice_biomarkers import VoiceBiomarkers
vb = VoiceBiomarkers()
print('VoiceBiomarkers loaded successfully')
"
```

### Test 3: Language Analysis
```bash
python -c "
from language_analysis import LanguageAnalyzer
la = LanguageAnalyzer()
print('LanguageAnalyzer loaded successfully')
"
```

### Test 4: Summary Generator
```bash
python -c "
from summary_generator import SummaryGenerator
sg = SummaryGenerator()
print('SummaryGenerator loaded successfully')
"
```

### Test 5: Full Pipeline
```bash
python main.py
```

## 🚀 Running the Application

### Command Line Mode
```bash
python main.py
```

### Web Dashboard Mode
```bash
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`

## 📦 Dependency Management

### Update Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Check for Outdated Packages
```bash
pip list --outdated
```

### Freeze Current Environment
```bash
pip freeze > requirements.txt
```

## 🔒 System-Level Dependencies

Some packages require system libraries:

**Ubuntu/Debian:**
```bash
sudo apt-get install libsndfile1
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install libsndfile
brew install ffmpeg
```

**Windows:** 
FFmpeg can be installed via chocolatey:
```bash
choco install ffmpeg
```

## 📝 Configuration Files

Create a `.env` file for configuration (optional):

```env
# Audio Processing
SAMPLE_RATE=22050
N_MFCC=13

# Model Configuration
WHISPER_MODEL=base
EMOTION_THRESHOLD=0.5

# Output Settings
OUTPUT_DIR=./outputs
LOG_LEVEL=INFO
```

## 🐛 Debugging

Enable verbose logging:
```bash
export PYTHONVERBOSE=1
python main.py
```

Check installation details:
```bash
pip show librosa
pip show whisper
```

## ✅ Post-Installation Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] All dependencies installed
- [ ] Audio directory created
- [ ] Test files placed in audio/
- [ ] All modules import successfully
- [ ] main.py runs without errors
- [ ] Streamlit dashboard launches

## 🆘 Getting Help

If installation issues persist:
1. Check Python version: `python --version`
2. Verify pip: `pip --version`
3. Check environment: `which python` (Unix) or `where python` (Windows)
4. Review error messages carefully
5. Search documentation for specific error codes

## 📚 Reference

- [Python Official Docs](https://docs.python.org/)
- [Librosa Documentation](https://librosa.org/)
- [Whisper Documentation](https://github.com/openai/whisper)
- [Streamlit Docs](https://docs.streamlit.io/)

---

**Installation Complete!** You're ready to analyze voice data. See [README.md](README.md) for usage instructions.
