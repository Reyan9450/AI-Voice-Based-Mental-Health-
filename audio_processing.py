import librosa
import noisereduce as nr

def load_and_clean_audio(path):
    y, sr = librosa.load(path, sr=16000)
    y = nr.reduce_noise(y=y, sr=sr)
    y, _ = librosa.effects.trim(y)
    return y, sr
