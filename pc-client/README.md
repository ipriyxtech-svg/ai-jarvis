# PC Client (Rebuilt)

## Run

```powershell
cd C:\Users\Priyanshu\Downloads\Ai\pc-client
copy .\config.example.json .\config.json
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -u jarvis.py
```

## Behavior

- Always listening (no ENTER needed)
- Wake word: `jarvis`
- Wake window: 10 seconds after saying wake word
- Safe commands auto-allow
- `restart` and `shutdown` always confirmation-based

## Examples

- `jarvis open chrome`
- `jarvis open youtube lofi songs`
- `jarvis open explorer`
- `jarvis open vs code`
- `jarvis lock screen`
