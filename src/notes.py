import librosa
import numpy as np

FILE = "audio/guitar_la.mp3"  

# 1. Load the audio
y, sr = librosa.load(FILE, sr=None)

# 2. Estimate the frequence
f0, _, _ = librosa.pyin(
    y,
    fmin=librosa.note_to_hz("C2"),
    fmax=librosa.note_to_hz("C6"),
    sr=sr,
)

# 3. Remove the periods without note
f0 = f0[~np.isnan(f0)]

if len(f0) == 0:
    print("No note detected. Get closer.")
else:
    freq = np.median(f0) 
    print(f"Frequence: {freq:.1f} Hz")
    print(f"Note: {librosa.hz_to_note(freq)}")