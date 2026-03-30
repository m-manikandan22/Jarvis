"""
JARVIS Configuration System

Centralized configuration for all system components.
Optimized for 8GB RAM, offline-first operation.
"""

import os
from pathlib import Path

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    # Load .env from the project root directory
    env_path = Path(__file__).parent / '.env'
    load_dotenv(dotenv_path=env_path)
except ImportError:
    # python-dotenv not installed, skip
    pass

# =============================================
# BRAIN SETTINGS (LLM)
# =============================================

# Model for planning and reasoning
# Qwen2.5 0.5B (500M params, ~400MB RAM, VERY FAST)
BRAIN_MODEL = "qwen2.5:0.5b"

# Fallback models if qwen2.5:0.5b not available
FALLBACK_MODELS = ["qwen2.5:latest", "phi3:mini", "llama3.2:latest"]

# JSON-only mode (no conversational responses)
STRICT_JSON_MODE = True

# Max tokens for brain response
MAX_TOKENS = 512


# =============================================
# WEB SEARCH API (Optional - for better results)
# =============================================
# Google Custom Search API (free tier available)
# Get API key from: https://developers.google.com/custom-search/v1/overview
# Free tier: 100 searches/day

# Your Custom Search Engine ID
GOOGLE_CSE_ID = "60b233c2047a14e6d"  # User's search engine

# Set environment variable OR edit directly here:
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY", "")  # Your Google API key

# Search hierarchy:
# 1. DuckDuckGo (free) - for generic queries
# 2. Google API (if configured) - for recent/time-sensitive or when DDG fails
USE_GOOGLE_SEARCH = bool(GOOGLE_API_KEY and GOOGLE_CSE_ID)


# =============================================
# SCREEN CONTROL SETTINGS
# =============================================

# Tesseract OCR executable path (Windows)
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Screenshot save location
SCREENSHOT_PATH = "vision_buffer.png"

# PyAutoGUI safety (move mouse to top-left corner to stop)
PYAUTOGUI_FAILSAFE = True

# Typing speed (interval between keystrokes in seconds)
TYPING_INTERVAL = 0.05


# =============================================
# VOICE SETTINGS
# =============================================

# Voice mode enabled by default
VOICE_ENABLED = False

# Speech-to-Text Engine
# Options: "google" (requires internet), "sphinx" (offline but less accurate), "whisper" (best offline)
STT_ENGINE = "google"

# Whisper model (if using whisper)
# Options: "tiny", "base", "small" (base recommended for RAM constraints)
WHISPER_MODEL = "base"

# Text-to-Speech Engine
# Options: "pyttsx3" (offline, robotic), "piper" (offline, better quality)
TTS_ENGINE = "pyttsx3"

# pyttsx3 settings
TTS_RATE = 175  # Words per minute
TTS_VOLUME = 0.9  # 0.0 to 1.0

# Voice activation method
# Options: "push_to_talk", "wake_word"
ACTIVATION_METHOD = "push_to_talk"

# Wake word (if using wake_word activation)
WAKE_WORD = "jarvis"


# =============================================
# SAFETY SETTINGS
# =============================================

# Require confirmation for dangerous operations
REQUIRE_CONFIRMATION = True

# Operations that ALWAYS require confirmation
DANGEROUS_OPERATIONS = [
    "file_delete",
    "folder_delete", 
    "execute_command",
    "kill_process",
    "format",
    "rmdir",
    "del /s",
    "remove-item -recurse"
]

# Blocked commands (will never execute even with confirmation)
BLOCKED_COMMANDS = [
    "format c:",
    "rd /s /q c:\\",
    "rm -rf /",
    "del /f /s /q c:\\*"
]


# =============================================
# FILE SYSTEM SETTINGS
# =============================================

# User profile directory
USER_PROFILE = os.environ.get('USERPROFILE', 'C:\\Users\\ELCOT')

# Common directories
DESKTOP = os.path.join(USER_PROFILE, 'Desktop')
DOCUMENTS = os.path.join(USER_PROFILE, 'Documents')
DOWNLOADS = os.path.join(USER_PROFILE, 'Downloads')

# File search max depth
SEARCH_MAX_DEPTH = 5

# File size limit for reading (MB)
MAX_FILE_SIZE_MB = 10


# =============================================
# SYSTEM CONTROL SETTINGS
# =============================================

# Application shortcuts
APPS = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "firefox": r"C:\Program Files\Mozilla Firefox\firefox.exe",
    "notepad": "notepad.exe",
    "calc": "calc.exe",
    "explorer": "explorer.exe",
    "cmd": "cmd.exe",
    "powershell": "powershell.exe",
    "spotify": r"C:\Users\{}\AppData\Roaming\Spotify\Spotify.exe".format(os.environ.get('USERNAME', 'ELCOT')),
    "vscode": r"C:\Program Files\Microsoft VS Code\Code.exe",
}


# =============================================
# MEMORY OPTIMIZATION
# =============================================

# Target max RAM usage (MB)
MAX_RAM_MB = 4000

# Enable memory monitoring
MONITOR_MEMORY = True

# Warning threshold (MB)
MEMORY_WARNING_THRESHOLD = 3500


# =============================================
# LOGGING & DEBUG
# =============================================

# Enable debug mode (shows LLM raw output)
DEBUG_MODE = False

# Log file location
LOG_FILE = "jarvis.log"

# Color output
USE_COLORS = True


# =============================================
# HELPER FUNCTIONS
# =============================================

def get_tesseract_path():
    """Get Tesseract executable path, check if exists"""
    if os.path.exists(TESSERACT_PATH):
        return TESSERACT_PATH
    
    # Common alternative locations
    alternatives = [
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        r"C:\Tesseract-OCR\tesseract.exe"
    ]
    
    for path in alternatives:
        if os.path.exists(path):
            return path
    
    return None


def validate_config():
    """Validate critical configuration settings"""
    issues = []
    
    # Check Tesseract
    if not get_tesseract_path():
        issues.append("Tesseract OCR not found. Screen text reading will not work.")
    
    return issues


if __name__ == "__main__":
    # Test configuration
    print("JARVIS Configuration Test")
    print("=" * 60)
    print(f"Brain Model: {BRAIN_MODEL}")
    print(f"Max RAM: {MAX_RAM_MB} MB")
    print(f"Tesseract: {get_tesseract_path() or 'NOT FOUND'}")
    print(f"Voice Enabled: {VOICE_ENABLED}")
    print(f"STT Engine: {STT_ENGINE}")
    print(f"TTS Engine: {TTS_ENGINE}")
    print()
    
    issues = validate_config()
    if issues:
        print("Configuration Issues:")
        for issue in issues:
            print(f"  ⚠️  {issue}")
    else:
        print("✅ All configuration checks passed")
