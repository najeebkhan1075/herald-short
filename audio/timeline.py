# Herald of Free Enterprise picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 4.024, 2: 8.571, 3: 13.014, 4: 17.116, 5: 22.083, 6: 25.897, 7: 29.292, 8: 31.953, 9: 34.746, 10: 37.119, 11: 39.832, 12: 43.83, 13: 47.434, 14: 51.982}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # setting: left Zeebrugge for Dover
SETTING_END = SENT[3]                    # aboard: passengers, crew, vehicles
HOOP = SENT[3]
SLIP = SENT[3]                           # aboard clank
BURST_SENT = 27.422                      # bow wave "poured" through the doors
BURST = 27.422
NOWARN = SENT[5]                         # from the bridge
BLAST = SENT[7]                          # luckily: rested on a sandbank
WALL = SENT[7] + 1.5
GALLONS = 34.457                         # one hundred and ninety-three died (quiet)
WAVE = SENT[5]                           # bridge / no warning light
TEA = SENT[9]                            # tray of water
WAKE = SENT[14]                          # memorials remember
SNAP = 27.422                            # water pouring in
DIED2 = SENT[8]
LUCKILY = SENT[7]
UNLUCKY = SENT[8]
VAT = SENT[10]                           # tilt it slightly
HOOPS = SENT[9]
STRAIN = 24.435                          # "warning" light
BALLOON = SENT[9]                        # tray analogy
POP = 43.565                             # the whole tray "flips"
AFTER = SENT[13]                         # afterwards: indicators and cameras
CENTURY = SENT[14]
THEATRE = SENT[14]                       # memorial footsteps
STILL = SENT[14]
END = DUR

# music dropout: silent from the bow wave pouring in through the capsize
# and the death toll, returning at the tray analogy.
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = SENT[9]
CRASH = SNAP
BOWL_ANALOGY = SENT[10]  # tilt it slightly
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
