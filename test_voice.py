"""
Voice Diagnostics - Test JARVIS Voice System

This script tests the voice components individually to help diagnose issues.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 70)
print("JARVIS VOICE DIAGNOSTICS")
print("=" * 70)
print()

# Test 1: Import modules
print("1. Testing module imports...")
try:
    import config
    print("   ✅ config.py imported")
except Exception as e:
    print(f"   ❌ config.py import failed: {e}")
    sys.exit(1)

try:
    from modules.voice import VoiceInterface, TextToSpeech, SpeechToText
    print("   ✅ voice module imported")
except Exception as e:
    print(f"   ❌ voice module import failed: {e}")
    sys.exit(1)

print()

# Test 2: Check dependencies
print("2. Checking voice dependencies...")
try:
    import pyttsx3
    print("   ✅ pyttsx3 installed")
except ImportError:
    print("   ❌ pyttsx3 NOT installed - Run: pip install pyttsx3")

try:
    import speech_recognition
    print("   ✅ SpeechRecognition installed")
except ImportError:
    print("   ❌ SpeechRecognition NOT installed - Run: pip install SpeechRecognition")

try:
    import pyaudio
    print("   ✅ PyAudio installed")
except ImportError:
    print("   ⚠️  PyAudio NOT installed - STT won't work without it")
    print("      Download from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio")

print()

# Test 3: Initialize TTS
print("3. Testing Text-to-Speech (TTS)...")
try:
    tts = TextToSpeech()
    if tts.tts:
        print("   ✅ TTS engine initialized")
        print("   🔊 Testing voice output...")
        tts.speak("Hello! This is a test of the Jarvis voice system.")
        print("   ✅ If you heard speech, TTS is working!")
    else:
        print("   ❌ TTS engine failed to initialize")
except Exception as e:
    print(f"   ❌ TTS test failed: {e}")

print()

# Test 4: Initialize Voice Interface
print("4. Testing VoiceInterface...")
try:
    voice = VoiceInterface()
    print(f"   Voice enabled: {voice.enabled}")
    print(f"   TTS initialized: {voice.tts is not None}")
    print(f"   STT initialized: {voice.stt is not None}")
    
    if voice.tts:
        print("   🔊 Testing respond() method...")
        voice.enabled = True  # Force enable
        voice.respond("This is a test of the respond method.")
        print("   ✅ If you heard speech, voice output is working!")
    
except Exception as e:
    print(f"   ❌ VoiceInterface test failed: {e}")

print()

# Test 5: Configuration
print("5. Current voice configuration:")
print(f"   VOICE_ENABLED: {config.VOICE_ENABLED}")
print(f"   STT_ENGINE: {config.STT_ENGINE}")
print(f"   TTS_ENGINE: {config.TTS_ENGINE}")
print(f"   TTS_RATE: {config.TTS_RATE}")
print(f"   TTS_VOLUME: {config.TTS_VOLUME}")

print()
print("=" * 70)
print("DIAGNOSIS COMPLETE")
print("=" * 70)
print()
print("Common Issues:")
print("  • No sound? Check Windows volume settings")
print("  • PyAudio missing? Download pre-built wheel")
print("  • pyttsx3 error? Try: pip install --upgrade pyttsx3")
print("  • Still not working? Try: pip install --upgrade pywin32")
print()
print("To enable voice in JARVIS:")
print("  1. Type: python main.py")
print("  2. Type: voice on")
print("  3. Speak your command OR type it")
print()
