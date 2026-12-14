import librosa
import numpy as np
import pandas as pd

HOP = 512

def detect_note(file_path, mininum_duration=0.25, window_size=7):
    # 1. Load the audio
    y, sr = librosa.load(file_path, sr=None)

    # 2. Estimate the frequency
    f0, _, _ = librosa.pyin(
        y,
        fmin=librosa.note_to_hz("C2"),
        fmax=librosa.note_to_hz("C6"),
        sr=sr,
        hop_length=HOP,
    )
    times = librosa.times_like(f0, sr=sr, hop_length=HOP)
    gross_midi = np.round(librosa.hz_to_midi(f0)) # frames without note will be NaN
    midi = (
        pd.Series(gross_midi)
        .rolling(window_size, center=True, min_periods=1)
        .median()
        .to_numpy(copy=True)
    )
    midi[np.isnan(gross_midi)] = np.nan  # keep NaN for frames without note
    midi = np.round(midi)  # round to nearest integer

    # 3. Make consecutive frames with the same note have the same midi value
    groups = []
    current_group = None # [midi, start_time, end_time]
    for t, m in zip(times, midi):
        if np.isnan(m):
            if current_group:
                groups.append(current_group)
                current_group = None
        elif current_group and m == current_group[0]:
            current_group[2] = t
        else:
            if current_group:
                groups.append(current_group)
            current_group = [m, t, t]
    if current_group:
        groups.append(current_group)

    # 4. Delete groups with duration less than 0.1s
    notes = []
    for m, start_time, end_time in groups:
        duration = end_time - start_time
        if duration >= mininum_duration:
            notes.append(
                {
                "note": librosa.midi_to_note(int(m)),
                "midi": int(m),
                "start_time": start_time,
                "duration": duration,
                }
            )
    return notes

if __name__ == "__main__":
    for n in detect_note("audio/sequence.mp3", 0.25, 7):
        note_name = n["note"].replace("♯", "#")
        print(f"Note: {note_name}, MIDI: {n['midi']}, Start Time: {n['start_time']:.2f}s, Duration: {n['duration']:.2f}s")