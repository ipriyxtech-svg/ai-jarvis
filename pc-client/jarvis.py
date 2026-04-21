import json
import time
import uuid
from pathlib import Path

from actions import run_action
from command_router import has_wake, load_commands, normalize, parse_command
from stt import record_wav, select_input_device, transcribe_vosk
from tts import speak

ROOT = Path(__file__).resolve().parent


def load_config():
    return json.loads((ROOT / "config.json").read_text())


def main():
    cfg = load_config()
    commands = load_commands()

    wake_word = cfg.get("wakeWord", "jarvis")
    listen_seconds = float(cfg.get("listenSeconds", 2.5))

    model_dir = (ROOT / cfg.get("modelDir")).resolve()
    device = select_input_device(cfg.get("deviceIndex"))

    tmp = ROOT / ".tmp"
    tmp.mkdir(exist_ok=True)

    print("🔥 Jarvis READY")

    while True:
        wav = tmp / f"{uuid.uuid4().hex}.wav"

        record_wav(listen_seconds, wav, device)
        text = normalize(transcribe_vosk(wav, model_dir))
        wav.unlink(missing_ok=True)

        if not text:
            continue

        print("[jarvis] You said:", text)

        matched, stripped = has_wake(text, wake_word)

        if not matched:
            continue

        # 🔥 CASE 1: SAME LINE COMMAND
        if stripped:
            cmd, reply = parse_command(stripped, commands)
        else:
            # 🔥 CASE 2: separate command
            speak("Haan boliye")

            wav2 = tmp / f"{uuid.uuid4().hex}.wav"
            record_wav(6, wav2, device)

            stripped = normalize(transcribe_vosk(wav2, model_dir))
            wav2.unlink(missing_ok=True)

            if not stripped:
                continue

            print("[jarvis] Command:", stripped)
            cmd, reply = parse_command(stripped, commands)

        if not cmd:
            print("❌ No command matched")
            continue

        ok, err = run_action(cmd, stripped)

        if ok:
            print("✅ Done")
            speak(reply or "Done")
        else:
            print("❌ Error:", err)

        time.sleep(0.2)


if __name__ == "__main__":
    main()