# Jarvis Full Device Assistant

A voice-controlled AI assistant for Windows that can control your PC through voice commands. Built with Python (client) and Node.js (server).

## 📁 Project Structure

```
Ai/
├── server/          # Central Node.js brain (API server)
├── pc-client/       # Windows always-listening Jarvis client
├── config/          # Central allowlisted commands configuration
├── mobile-app/      # Android integration notes
└── voice/           # Voice pipeline documentation
```

## 🚀 Quick Start (Windows)

### Prerequisites
- Python 3.x
- Node.js (for server)
- Microphone

### 1) PC Client Setup

```powershell
cd C:\Users\Priyanshu\Desktop\Ai\pc-client
copy .\config.example.json .\config.json
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -u jarvis.py
```

### 2) Speak Commands

**Wake word:** `jarvis`

**Command examples:**
- `jarvis open chrome`
- `jarvis open explorer`
- `jarvis open youtube lofi songs`
- `jarvis open vs code`
- `jarvis lock screen`

**Safety features:**
- Non-destructive commands auto-run
- Destructive commands (`restart`, `shutdown`) always require confirmation

## 🔧 Optional Server Setup

```powershell
cd C:\Users\Priyanshu\Desktop\Ai\server
npm install
npm run start
```

The server runs on `http://localhost:8787` and provides:
- Health check endpoint
- Intent recognition API
- Command dispatch system

## ⚙️ Configuration

### PC Client Config (`pc-client/config.json`)
```json
{
  "wakeWord": "jarvis",
  "wakeEnabled": true,
  "wakeWindowSeconds": 10,
  "listenSeconds": 2.5,
  "safeMode": true,
  "autoAllowSafeCommands": true,
  "enableTTS": true,
  "serverHttpUrl": "http://localhost:8787"
}
```

### Commands Config (`config/commands.json`)
Central command definitions with safety levels and synonyms. Add custom commands here.

## 🎤 Supported Commands

### Application Control
- **Open:** chrome, brave, vscode, explorer, notepad, calculator, telegram, youtube, google
- **Close:** chrome, brave, vscode, explorer, notepad, calculator, telegram

### System Commands
- `lock screen` - Lock your PC
- `restart` - Restart system (requires confirmation)
- `shutdown` - Shutdown system (requires confirmation)

## 🔒 Safety Features

- **Safe Mode:** Enabled by default
- **Auto-allow:** Safe commands run automatically
- **Confirmation:** Destructive commands require manual approval
- **Allowlist:** Only configured commands can be executed

## 📦 Dependencies

### PC Client
- `sounddevice` - Audio input/output
- `vosk` - Speech recognition
- `pyttsx3` - Text-to-speech
- `requests` - HTTP client
- `numpy` - Numerical operations

### Server
- `express` - Web framework
- `cors` - Cross-origin support

## 🛠️ Development

### Adding New Commands
1. Edit `config/commands.json`
2. Add command with synonyms and safety level
3. Restart pc-client

### Custom Wake Words
Edit `wakeWord` in `pc-client/config.json`

## 📝 Notes

- Voice model: Vosk small English model (0.15)
- Wake window: 10 seconds after wake word detection
- Listen duration: 2.5 seconds per command
