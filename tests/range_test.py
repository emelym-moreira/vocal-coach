from range import vocal_range

def note(name, midi, duration=1.0):
    return {"note": name, "midi": midi, "start": 0, "duration": duration}

def test_basic_range():
    r = vocal_range([note("C3", 48), note("G3", 55), note("E4", 64)])
    assert r["lowest_note"] == "C3"
    assert r["highest_note"] == "E4"
    assert r["semitones"] == 16

def test_ignore_short_notes():
    r = vocal_range([note("C3", 48), note("C6", 84, duration=0.1)])
    assert r["highest_note"] == "C3"

def test_no_notes():
    r = vocal_range([])
    assert r is None