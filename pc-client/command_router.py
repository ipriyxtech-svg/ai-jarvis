import json
import re
from pathlib import Path
from difflib import SequenceMatcher

ROOT = Path(__file__).resolve().parent
COMMANDS_PATH = (ROOT.parent / "config" / "commands.json").resolve()


def load_commands():
    return json.loads(COMMANDS_PATH.read_text())


def normalize(text):
    text = (text or "").lower()
    text = re.sub(r"[^a-z0-9 ]+", " ", text)
    return text.strip()


def _sim(a, b):
    return SequenceMatcher(None, a, b).ratio()


# 🔥 FIXED WAKE WORD (VERY IMPORTANT)
def has_wake(text, wake_word):
    t = normalize(text)
    words = t.split()

    for i, w in enumerate(words[:3]):
        if _sim(w, wake_word) > 0.6 or w in ["jarvis", "jariv"]:
            # 👉 SAME LINE COMMAND SUPPORT
            return True, " ".join(words[i + 1:])

    return False, t


# 🔥 FINAL PARSER (CLEAN)
def parse_command(text, commands):
    t = normalize(text)

    if not t:
        return None, ""

    # ===========================
    # 🔥 EXACT MATCH FIRST
    # ===========================
    for key, cfg in commands.items():
        for phrase in cfg["synonyms"]:
            if phrase in t:
                return key, f"{phrase}"

    # ===========================
    # 🔥 GENERIC FALLBACK
    # ===========================
    if t.startswith("open"):
        return "_generic_open", t

    if t.startswith("close") or t.startswith("band"):
        return "_generic_close", t

    return None, ""