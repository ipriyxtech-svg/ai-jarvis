import json
import wave
import time
from pathlib import Path

import numpy as np
import sounddevice as sd

# =========================
# 🎤 DEVICE SELECT
# =========================
def select_input_device(device_index=None):
    try:
        if device_index is not None:
            return device_index
        return sd.default.device[0]
    except:
        return None


# =========================
# 🔥 SMART RECORD (FIXED)
# =========================
def record_wav(seconds, out_path: Path, device=None, samplerate=16000):
    threshold = 300
    silence_limit = 1.2
    max_duration = seconds  # 🔥 hard limit

    chunk_size = 1024
    silence_chunks = int(silence_limit * samplerate / chunk_size)

    recording = []
    silent_count = 0
    started = False

    start_time = time.time()

    def callback(indata, frames, time_info, status):
        nonlocal silent_count, started

        volume = np.linalg.norm(indata)

        if volume > threshold:
            started = True
            silent_count = 0
            recording.append(indata.copy())
        elif started:
            recording.append(indata.copy())
            silent_count += 1

    with sd.InputStream(
        samplerate=samplerate,
        channels=1,
        dtype="int16",
        blocksize=chunk_size,
        device=device,
        callback=callback,
    ):
        while True:
            sd.sleep(100)

            # 🔥 stop if silence
            if started and silent_count > silence_chunks:
                break

            # 🔥 hard timeout (IMPORTANT FIX)
            if time.time() - start_time > max_duration:
                break

    # 🔥 ensure something is recorded
    if not recording:
        # fallback: record fixed short audio
        audio = sd.rec(int(1 * samplerate), samplerate=samplerate, channels=1, dtype="int16", device=device)
        sd.wait()
    else:
        audio = np.concatenate(recording, axis=0)

    with wave.open(str(out_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(samplerate)
        wf.writeframes(audio.tobytes())


# =========================
# 🔥 VOSK (OPTIMIZED)
# =========================
_model_cache = None


def transcribe_vosk(wav_path: Path, model_dir: Path, grammar_phrases=None):
    from vosk import Model, KaldiRecognizer

    global _model_cache

    if _model_cache is None:
        _model_cache = Model(str(model_dir))

    def decode(use_grammar):
        if use_grammar and grammar_phrases:
            grammar = json.dumps(grammar_phrases + ["[unk]"])
            rec = KaldiRecognizer(_model_cache, 16000, grammar)
        else:
            rec = KaldiRecognizer(_model_cache, 16000)

        with wave.open(str(wav_path), "rb") as wf:
            while True:
                data = wf.readframes(4000)
                if not data:
                    break
                rec.AcceptWaveform(data)

        result = rec.FinalResult()
        return json.loads(result).get("text", "")

    text = decode(True)

    if not text and grammar_phrases:
        text = decode(False)

    return text.strip()