# Jarvis Full Device Assistant (Rebuilt)

This project is rebuilt from scratch with a clean structure:

- `server/` -> central Node.js brain (health + intent + dispatch API)
- `pc-client/` -> Windows always-listening Jarvis (wake word + command execution)
- `config/` -> central allowlisted commands
- `mobile-app/` -> Android integration notes
- `voice/` -> voice pipeline notes

## Quick Start (Windows)

### 1) PC client setup

```powershell
cd C:\Users\Priyanshu\Downloads\Ai\pc-client
copy .\config.example.json .\config.json
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -u jarvis.py
```

### 2) Speak commands

Wake word: `jarvis`

Examples:
- `jarvis open chrome`
- `jarvis open explorer`
- `jarvis open youtube lofi songs`
- `jarvis open vs code`
- `jarvis lock screen`

Non-destructive commands auto-run.  
Destructive commands (`restart`, `shutdown`) always require confirmation.

## Optional server setup

```powershell
cd C:\Users\Priyanshu\Downloads\Ai\server
npm install
npm run start
```
