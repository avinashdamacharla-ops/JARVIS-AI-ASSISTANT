# JARVIS AI Assistant

A beginner-friendly, Python voice assistant for Windows. JARVIS listens for commands that begin with "Jarvis" and can open common applications and websites, search Google, tell the time, and stop listening.

## Features

- Voice input through a microphone
- Spoken responses using text-to-speech
- Open Windows Notepad and Calculator
- Open YouTube and Google
- Search Google using a spoken query
- Tell the current time
- Stop the assistant with "Jarvis, stop" or "Jarvis, goodbye"

## Requirements

- Windows 10 or Windows 11
- Python installed
- A working microphone
- Internet connection for Google speech recognition
- Packages listed in `requirements.txt`

## Installation

1. Clone or download this repository.
2. Open Command Prompt or PowerShell in the project folder.
3. (Recommended) Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt and run:

   ```bat
   .venv\Scripts\activate.bat
   ```

4. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

   **Note:** PyAudio installation can depend on your Python version and Windows setup. If installation fails, install a PyAudio build compatible with your Python version and Windows architecture.

## Run JARVIS

Run this command:

```bash
python JARVIS.PY
```

Wait for the startup message, then say a command beginning with "Jarvis", for example:

- "Jarvis, open Notepad"
- "Jarvis, open Calculator"
- "Jarvis, open YouTube"
- "Jarvis, open Google"
- "Jarvis, search for Python tutorials"
- "Jarvis, what time is it"
- "Jarvis, stop"

## How it works

- SpeechRecognition captures microphone audio and uses Google's speech-recognition service.
- pyttsx3 speaks responses using the computer's available text-to-speech engine.
- Python standard-library modules handle opening applications, websites, Google searches, and the time.

## Troubleshooting

- **Microphone error:** Check Windows microphone permissions and confirm a microphone is connected.
- **Speech recognition error:** Check your internet connection.
- **PyAudio installation error:** Check compatibility between your Python version, Windows architecture, and PyAudio.
- **No spoken response:** Check Windows audio output and text-to-speech settings.

## Project files

- `JARVIS.PY` — main assistant program
- `requirements.txt` — Python dependencies
- `.gitignore` — files Git should ignore
- `LICENSE` — MIT License

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
