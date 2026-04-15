# JARVIS — Your Personal AI Assistant
> *Just A Rather Very Intelligent System*  
> Powered by **Anthropic Claude** • Wake phrase: **"Hey JARVIS wake up buddy"**

---

#Quick Start

# Step 1 — Install Python
Download Python 3.9+ from https://www.python.org/downloads/  
Make sure you check **"Add Python to PATH"** during installation.

# Step 2 — Run the setup script
**Windows:**
```
Double-click  setup.bat
```
**macOS / Linux:**
```bash
chmod +x setup.sh && ./setup.sh
```

### Step 3 — Add your Anthropic API Key
1. Go to https://console.anthropic.com and sign up / log in
2. Click **API Keys** → **Create Key**
3. Copy the key
4. Open `jarvis.py` in any text editor
5. Replace `YOUR_ANTHROPIC_API_KEY_HERE` with your key

### Step 4 — Run JARVIS
```bash
python jarvis.py          # Windows
python3 jarvis.py         # macOS / Linux
```

---

#Wake Phrase

Say clearly into your microphone:

> **"Jarvis"**

JARVIS will reply and then listen for your command.

---

#Voice Commands

| Category       | Say something like…                                   |
|----------------|------------------------------------------------------|
| **Time / Date**| "What time is it?" / "What's today's date?"         |
| **Open Apps**  | "Open Chrome" / "Launch Spotify" / "Start Notepad"  |
| **Web Search** | "Search for Python tutorials"                        |
| **YouTube**    | "YouTube lo-fi music" / "Play Coldplay on YouTube"  |
| **Maps**       | "Directions to the nearest hospital"                 |
| **News**       | "Open the news"                                      |
| **Wikipedia**  | "Wikipedia artificial intelligence"                  |
| **Screenshot** | "Take a screenshot"                                  |
| **System**     | "Lock the PC" / "Volume up" / "Mute"                |
| **Shutdown**   | "Shutdown" / "Restart" / "Sleep"                     |
| **AI Chat**    | Ask anything — JARVIS replies via Claude AI         |
| **Help**       | "What can you do?" / "Help"                         |
| **Exit**       | "Goodbye" / "Bye JARVIS" / "Go to sleep"            |

---

#Customisation (inside jarvis.py)

| Setting           | Description                           | Default                     |
|-------------------|---------------------------------------|-----------------------------|
| `WAKE_PHRASE`     | The phrase that activates JARVIS      | "hey jarvis wake up buddy"  |
| `VOICE_RATE`      | Speaking speed (words per minute)     | 185                         |
| `VOICE_VOLUME`    | Volume (0.0 – 1.0)                    | 1.0                         |
| `LISTEN_TIMEOUT`  | Seconds to wait before giving up      | 6                           |

---

#Troubleshooting

**"PyAudio installation fails on Windows"**  
→ Download the correct .whl from https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio  
→ Then `pip install <downloaded_file.whl>`

**"No module named speech_recognition"**  
→ Run: `pip install SpeechRecognition`

**JARVIS can't hear me**  
→ Check that your microphone is set as the default input device in system settings.

**JARVIS misses the wake phrase**  
→ Speak clearly and slightly slower. The phrase is matched by substring, so partial matches work too.

---

# 📋Requirements

- Python 3.9+
- Microphone
- Internet connection (Google Speech API + Anthropic API)
- Anthropic API Key (free tier available)

