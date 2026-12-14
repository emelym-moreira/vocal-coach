def vocal_range(notes, minimum_duration=0.4):
    """
    Given a list of notes, return the vocal range as a dictionary with the lowest and highest notes.
    """
    valid = [n for n in notes if n["duration"] >= minimum_duration]
    if not valid:
        return None

    low = min(valid, key=lambda n: n["midi"])
    high = max(valid, key=lambda n: n["midi"])

    return {"lowest_note": low["note"], "highest_note": high["note"], "lowest_midi": low["midi"], "highest_midi": high["midi"], "semitones": high["midi"] - low["midi"]}

if __name__ == "__main__":
    from sequence import detect_note

    notes = detect_note("audio/sequence.mp3", 0.25, 7)
    print(vocal_range(notes))