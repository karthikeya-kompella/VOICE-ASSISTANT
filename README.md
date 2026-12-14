# Voice Assistant

A Python desktop voice assistant for Windows: it listens through the
microphone, understands spoken commands and talks back. My first voice
assistant — the starting point for [Jarvis 2.0](https://github.com/karthikeya-kompella/jarvis-version2.O).

---

## Features

- Time-based greeting on start-up (morning / afternoon / evening)
- Speech-to-text with Google's speech recognition (Indian English)
- Text-to-speech replies with Windows SAPI5 voices
- Wikipedia summaries read aloud
- Opens YouTube, Google and Stack Overflow; launches VS Code
- Plays music from a local folder
- Tells the time
- Closes running apps (Notepad, Calculator) by process name
- Shuts down the PC on command

## Tech Stack

| Purpose | Library |
|---|---|
| Speech recognition | `SpeechRecognition` (Google Web Speech API) |
| Text-to-speech | `pyttsx3` (SAPI5) |
| Knowledge | `wikipedia` |
| Processes | `psutil` |
| Browser / apps | `webbrowser`, `os`, `subprocess` |

## How It Works

```
Microphone ─► SpeechRecognition ─► text command
                                        │
                     keyword matching (if / elif on the text)
                                        │
          ┌──────────┬──────────┬───────┴───┬──────────┬───────────┐
      Wikipedia   websites    music       time    close app   shutdown
                                        │
                                  pyttsx3 speaks the reply
```

## Getting Started

Windows only (uses SAPI5 voices and Windows paths).

```bash
git clone https://github.com/karthikeya-kompella/VOICE-ASSISTANT.git
cd VOICE-ASSISTANT
pip install pyttsx3 SpeechRecognition wikipedia psutil pyaudio
python jarvis.py
```

Before running, edit the paths in `jarvis.py` for your machine: the music
folder (`C:\music`) and the VS Code path used by "open code".

## Voice Commands

| Say | Does |
|---|---|
| "wikipedia &lt;topic&gt;" | Reads a 2-sentence summary |
| "open youtube / google / stackoverflow" | Opens the site |
| "play music" | Plays a song from the music folder |
| "what's the time" | Speaks the current time |
| "open code" | Launches VS Code |
| "close notepad / calculator" | Closes the app |
| "shutdown the system" | Shuts down the PC |
| "exit" | Stops the assistant |

## Author

**Karthikeya Kompella** — [GitHub](https://github.com/karthikeya-kompella) ·
[LinkedIn](https://www.linkedin.com/in/karthikeyakompella/)
