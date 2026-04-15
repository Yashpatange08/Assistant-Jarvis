"""
Wake phrase : "hey jarvis wake up buddy"
"""

import os
import sys
import datetime
import threading
import subprocess
import webbrowser
import platform

import speech_recognition as sr
import pyttsx3
import google.generativeai as genai


GEMINI_API_KEY   = "" #Generate and paste your Key

WAKE_PHRASE      = "jarvis"
VOICE_RATE       = 185
VOICE_VOLUME     = 1.0
LISTEN_TIMEOUT   = 6
PHRASE_LIMIT     = 12
AMBIENT_DURATION = 0.6


if platform.system() == "Windows":
    os.system("color")

C_RESET  = "\033[0m"
C_CYAN   = "\033[96m"
C_YELLOW = "\033[93m"
C_GREEN  = "\033[92m"
C_RED    = "\033[91m"
C_BLUE   = "\033[94m"
C_GRAY   = "\033[90m"
C_BOLD   = "\033[1m"

def banner():
    print(f"""
{C_CYAN}{C_BOLD}
 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 ░                                                          ░
 ░    ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗              ░
 ░    ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝              ░
 ░    ██║███████║██████╔╝██║   ██║██║███████╗              ░
 ░ ██╗██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║              ░
 ░ ╚████║██║  ██║██║  ██║ ╚████╔╝ ██║███████║              ░
 ░  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝              ░
 ░                                                          ░
 ░     Just A Rather Very Intelligent System                ░
 ░         Powered by Google Gemini  (100% FREE)            ░
 ░                                                          ░
 ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
{C_RESET}""")

def log(tag, msg, color=C_GRAY):
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"{color}[{ts}] [{tag}]{C_RESET} {msg}")


#  TEXT-TO-SPEECH


_engine   = None
_tts_lock = threading.Lock()

import pyttsx3

_engine = None
_tts_lock = threading.Lock()

def _init_tts():
    global _engine
    _engine = pyttsx3.init()
    _engine.setProperty("rate", VOICE_RATE)
    _engine.setProperty("volume", VOICE_VOLUME)
    voices = _engine.getProperty("voices")
    if voices:
        _engine.setProperty("voice", voices[0].id)

def speak(text: str):
    log("JARVIS", text, C_CYAN)
    if _engine is None:
        return
    with _tts_lock:
        try:
            _engine.say(text)
            _engine.runAndWait()
        except Exception as e:
            log("ERR", f"TTS failed: {e}", C_RED)
def speak(text: str):
    log("JARVIS", text, C_CYAN)
    with _tts_lock:
        _engine.say(text)
        _engine.runAndWait()

# ─────────────────────────────────────────────────────────────
#  SPEECH RECOGNITION
# ─────────────────────────────────────────────────────────────

_recognizer = sr.Recognizer()
_recognizer.pause_threshold        = 0.8
_recognizer.dynamic_energy_threshold = True

def listen_once(prompt_log: str = "Listening…") -> str:
    log("MIC", prompt_log, C_YELLOW)
    try:
        with sr.Microphone() as source:
            _recognizer.adjust_for_ambient_noise(source, duration=AMBIENT_DURATION)
            audio = _recognizer.listen(
                source,
                timeout=LISTEN_TIMEOUT,
                phrase_time_limit=PHRASE_LIMIT,
            )
        text = _recognizer.recognize_google(audio).lower().strip()
        log("YOU", text, C_GREEN)
        return text
    except sr.WaitTimeoutError:
        return ""
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        log("ERR", f"Speech API error: {e}", C_RED)
        return ""
    except Exception as e:
        log("ERR", str(e), C_RED)
        return ""

# Model
_model = None
_chat  = None

SYSTEM_PROMPT = (
    "You are JARVIS, Just A Rather Very Intelligent System from Iron Man. "
    "Rules: "
    "1. Be concise, smart, and slightly witty. "
    "2. Call the user 'sir' or 'boss' occasionally. "
    "3. Keep ALL replies to 2-4 short sentences — they are read aloud by text-to-speech. "
    "4. Use plain text only — no asterisks, no hashtags, no bullet points, no markdown. "
    "5. If you cannot do something, say so briefly."
)

def init_gemini():
    global _model, _chat
    genai.configure(api_key=GEMINI_API_KEY)
    _model = genai.GenerativeModel(
    model_name="gemini-2.0-flash",   # or gemini-2.5-flash
    system_instruction=SYSTEM_PROMPT,
    generation_config=genai.GenerationConfig(
        max_output_tokens=250,
        temperature=0.7,
    ),
)
    _chat = _model.start_chat(history=[])

def ask_gemini(user_text: str) -> str:
    global _chat
    try:
        now_str = datetime.datetime.now().strftime("%A %B %d %Y, %I:%M %p")
        full_text = f"[Date/time: {now_str}]\nUser: {user_text}"
        response  = _chat.send_message(full_text)
        return response.text.strip()
    except Exception as e:
        log("ERR", f"Gemini error: {e}", C_RED)
        return "I hit an error reaching my AI brain, sir. Check your API key or internet connection."

def reset_chat():
    global _chat
    _chat = _model.start_chat(history=[])

# Pc Controll

WINDOWS_APPS = {
    "notepad":            "notepad.exe",
    "calculator":         "calc.exe",
    "paint":              "mspaint.exe",
    "word":               "winword",
    "excel":              "excel",
    "powerpoint":         "powerpnt",
    "outlook":            "outlook",
    "teams":              "teams",
    "file explorer":      "explorer.exe",
    "explorer":           "explorer.exe",
    "task manager":       "taskmgr.exe",
    "control panel":      "control",
    "settings":           "ms-settings:",
    "command prompt":     "cmd.exe",
    "cmd":                "cmd.exe",
    "terminal":           "wt.exe",
    "chrome":             "chrome",
    "google chrome":      "chrome",
    "firefox":            "firefox",
    "edge":               "msedge",
    "vlc":                "vlc",
    "spotify":            "spotify",
    "discord":            "discord",
    "visual studio code": "code",
    "vscode":             "code",
    "vs code":            "code",
    "zoom":               "zoom",
    "skype":              "skype",
    "whatsapp":           "whatsapp",
    "telegram":           "telegram",
    "steam":              "steam",
    "snipping tool":      "snippingtool.exe",
    "camera":             "microsoft.windows.camera:",
    "photos":             "ms-photos:",
    "wordpad":            "wordpad.exe",
    "sticky notes":       "stikynot.exe",
    "clock":              "ms-clock:",
    
    
}

MAC_APPS = {
    "safari":    "Safari",
    "chrome":    "Google Chrome",
    "firefox":   "Firefox",
    "finder":    "Finder",
    "terminal":  "Terminal",
    "notes":     "Notes",
    "calendar":  "Calendar",
    "mail":      "Mail",
    "spotify":   "Spotify",
    "vlc":       "VLC",
    "vscode":    "Visual Studio Code",
    "vs code":   "Visual Studio Code",
    "discord":   "Discord",
    "zoom":      "zoom.us",
    "calculator":"Calculator",
    "photos":    "Photos",
    "music":     "Music",
    "messages":  "Messages",
    "facetime":  "FaceTime",
    "keynote":   "Keynote",
}

def launch_app(app_name: str) -> bool:
    name    = app_name.lower().strip()
    os_name = platform.system()

    if os_name == "Windows":
        for key, cmd in WINDOWS_APPS.items():
            if key in name or name in key:
                try:
                    if cmd.startswith("ms-") or cmd.endswith(":"):
                        os.startfile(cmd)
                    else:
                        subprocess.Popen(cmd, shell=True)
                    return True
                except Exception as e:
                    log("ERR", f"Cannot open {cmd}: {e}", C_RED)
    elif os_name == "Darwin":
        for key, app in MAC_APPS.items():
            if key in name or name in key:
                try:
                    subprocess.Popen(["open", "-a", app])
                    return True
                except Exception as e:
                    log("ERR", f"Cannot open {app}: {e}", C_RED)
    else:
        try:
            subprocess.Popen([name], shell=True)
            return True
        except Exception:
            pass
    return False

def system_action(command: str):
    os_name = platform.system()
    if "shutdown" in command:
        speak("Initiating shutdown in 10 seconds, sir.")
        os.system("shutdown /s /t 10" if os_name == "Windows" else "sudo shutdown -h +1")
    elif "restart" in command or "reboot" in command:
        speak("Rebooting, sir.")
        os.system("shutdown /r /t 10" if os_name == "Windows" else "sudo reboot")
    elif "sleep" in command or "hibernate" in command:
        speak("Going to sleep.")
        if os_name == "Windows":
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        else:
            os.system("pmset sleepnow")
    elif "lock" in command:
        speak("Locking the system, sir.")
        if os_name == "Windows":
            os.system("rundll32.exe user32.dll,LockWorkStation")
        else:
            os.system("pmset displaysleepnow")
    elif "volume up" in command or "increase volume" in command:
        speak("Increasing volume.")
        if os_name != "Windows":
            os.system("osascript -e 'set volume output volume (output volume of (get volume settings) + 10)'")
    elif "volume down" in command or "decrease volume" in command:
        speak("Decreasing volume.")
        if os_name != "Windows":
            os.system("osascript -e 'set volume output volume (output volume of (get volume settings) - 10)'")
    elif "mute" in command:
        speak("Toggling mute.")
    elif "screenshot" in command:
        speak("Taking a screenshot now.")
        if os_name == "Windows":
            subprocess.Popen("snippingtool.exe", shell=True)
        elif os_name == "Darwin":
            os.system("screencapture -x ~/Desktop/jarvis_screenshot.png")
            speak("Screenshot saved to Desktop.")

def web_action(command: str) -> bool:
    c = command
    if "youtube" in c:
        q = c.replace("youtube","").replace("play","").replace("search","").strip()
        url = f"https://www.youtube.com/results?search_query={q.replace(' ','+')}" if q else "https://www.youtube.com"
        speak(f"Searching YouTube for {q}." if q else "Opening YouTube.")
        webbrowser.open(url); return True

    if "google" in c or ("search" in c and "youtube" not in c):
        q = c.replace("google","").replace("search","").replace("for","").strip()
        url = f"https://www.google.com/search?q={q.replace(' ','+')}" if q else "https://www.google.com"
        speak(f"Searching Google for {q}." if q else "Opening Google.")
        webbrowser.open(url); return True

    if "gmail" in c:
        webbrowser.open("https://mail.google.com"); speak("Opening Gmail."); return True
    if "weather" in c:
        webbrowser.open("https://www.weather.com"); speak("Opening weather forecast."); return True
    if "maps" in c or "directions" in c:
        q = c.replace("maps","").replace("directions","").replace("to","").strip()
        url = f"https://maps.google.com/maps?q={q.replace(' ','+')}" if q else "https://maps.google.com"
        webbrowser.open(url); speak(f"Opening Maps{' for '+q if q else ''}."); return True
    if "open website" in c or "go to" in c:
        site = c.replace("open website","").replace("go to","").strip()
        if "." not in site: site += ".com"
        if not site.startswith("http"): site = "https://" + site
        webbrowser.open(site); speak(f"Opening {site}."); return True
    if "news" in c:
        webbrowser.open("https://news.google.com"); speak("Opening Google News."); return True
    if "wikipedia" in c:
        q = c.replace("wikipedia","").strip()
        url = f"https://en.wikipedia.org/wiki/{q.replace(' ','_')}" if q else "https://en.wikipedia.org"
        webbrowser.open(url); speak(f"Opening Wikipedia{' for '+q if q else ''}."); return True
    return False

#Commnds toRoot

def handle_command(command: str):
    c = command.lower().strip()
    log("CMD", c, C_BLUE)

    if any(w in c for w in ["goodbye","bye jarvis","go to sleep","shut down jarvis","exit jarvis"]):
        speak("Goodbye sir. Call me anytime. Signing off.")
        sys.exit(0)

    if "what time" in c or "current time" in c or "tell me the time" in c:
        speak(f"The time is {datetime.datetime.now().strftime('%I:%M %p')}, sir.")
        return

    if "what date" in c or "today's date" in c or "what day" in c:
        speak(f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}.")
        return

    if any(w in c for w in ["shutdown","shut down","restart","reboot","sleep",
                              "hibernate","lock","volume up","volume down",
                              "increase volume","decrease volume","mute","screenshot"]):
        system_action(c); return

    if any(w in c for w in ["open","launch","start"]):
        app = c.replace("open","").replace("launch","").replace("start","").strip()
        if app and launch_app(app):
            speak(f"Opening {app} for you, sir."); return

    if web_action(c):
        return

    if "clear memory" in c or "forget everything" in c or "reset" in c:
        reset_chat(); speak("Memory cleared, sir. Fresh start."); return

    if "system info" in c or "computer info" in c:
        speak(f"Running {platform.system()} {platform.release()} on {platform.machine()}."); return

    if "what can you do" in c or "help" in c or "commands" in c:
        speak(
            "I can open apps, search Google or YouTube, tell you the time and date, "
            "control volume, take screenshots, lock the PC, and chat — powered by free Gemini AI."
        ); return
    
    if any(q in c for q in [
    "tell me about yourself",
    "who are you",
    "introduce yourself",
    "about yourself jarvis",
    "what are you jarvis"
]):
        speak(
        "I am J.A.R.V.I.S, sir — Just A Rather Very Intelligent System. "
        "I am your voice-controlled assistant, built to help with tasks like opening apps, web searches, system actions, and AI chat. "
        "Think of me as your personal desktop copilot."
    )
    return

    speak(ask_gemini(c))

# Wake Word Loop


def wake_word_loop():
    log("SYS", f'Say  "{WAKE_PHRASE}"  to activate JARVIS', C_YELLOW)
    while True:
        phrase = listen_once("Waiting for wake word…")
        if not phrase:
            continue
        if WAKE_PHRASE in phrase:
            log("SYS", "Wake word detected!", C_GREEN)
            speak("Yes sir, I'm online. What can I do for you?")
            command = listen_once("Listening for your command…")
            if command:
                handle_command(command)
            else:
                speak("I didn't catch that, sir. Say the wake phrase again when you need me.")
        else:
            log("SYS", f'Heard: "{phrase}" — waiting…', C_GRAY)

# Def main

def main():
    banner()

    if GEMINI_API_KEY in ("YOUR_GEMINI_API_KEY_HERE", "") or not GEMINI_API_KEY.strip():
        print(f"""
{C_RED}╔══════════════════════════════════════════════════════════╗
║  No API key found! Here's how to get your FREE key:     ║
║                                                          ║
║  1. Go to  https://aistudio.google.com/app/apikey        ║
║  2. Sign in with your Google account  (totally free)     ║
║  3. Click  "Create API Key"                              ║
║  4. Copy the key                                         ║
║  5. Open jarvis.py and paste it where it says:           ║
║     YOUR_GEMINI_API_KEY_HERE                             ║
╚══════════════════════════════════════════════════════════╝{C_RESET}
""")
        sys.exit(1)

    log("SYS", "Initialising speech engine…",   C_BLUE)
    _init_tts()
    log("SYS", "Connecting to Google Gemini…",  C_BLUE)

    try:
        init_gemini()
        log("SYS", "Gemini connected — all systems go!", C_GREEN)
    except Exception as e:
        print(f"{C_RED}Gemini connection failed: {e}{C_RESET}")
        print(f"{C_YELLOW}Check your key at https://aistudio.google.com/app/apikey{C_RESET}")
        sys.exit(1)

    speak(
        "J.A.R.V.I.S. online. Good to be of service, sir. "
        "Say hey JARVIS wake up buddy whenever you need me."
    )

    try:
        wake_word_loop()
    except KeyboardInterrupt:
        speak("Shutting down. Goodbye, sir.")
        sys.exit(0)

if __name__ == "__main__":
    main()
