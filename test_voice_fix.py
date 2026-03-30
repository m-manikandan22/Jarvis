"""
Quick Voice Test Script
Tests if TTS (pyttsx3) is working on your system
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import config

print("="*60)
print("JARVIS Voice Test")
print("="*60)

# Test 1: Check if pyttsx3 is installed
print("\n1. Checking if pyttsx3 is installed...")
try:
    import pyttsx3
    print("   ✅ pyttsx3 is installed")
except ImportError:
    print("   ❌ pyttsx3 is NOT installed")
    print("   FIX: pip install pyttsx3")
    sys.exit(1)

# Test 2: Initialize TTS engine
print("\n2. Initializing TTS engine...")
try:
    engine = pyttsx3.init()
    print("   ✅ TTS engine initialized")
except Exception as e:
    print(f"   ❌ TTS initialization failed: {e}")
    sys.exit(1)

# Test 3: Configure voice
print("\n3. Configuring voice settings...")
try:
    engine.setProperty('rate', config.TTS_RATE)
    engine.setProperty('volume', config.TTS_VOLUME)
    
    voices = engine.getProperty('voices')
    print(f"   ℹ️  Available voices: {len(voices)}")
    for i, voice in enumerate(voices[:3]):  # Show first 3
        print(f"      {i}: {voice.name}")
    
    print("   ✅ Voice settings configured")
except Exception as e:
    print(f"   ❌ Configuration failed: {e}")

# Test 4: Test speaking
print("\n4. Testing voice output...")
print("   🔊 You should hear: 'Voice test successful'")
try:
    engine.say("Voice test successful")
    engine.runAndWait()
    print("   ✅ Voice output completed")
except Exception as e:
    print(f"   ❌ Voice output failed: {e}")
    print("\n   TROUBLESHOOTING:")
    print("   - Check your speakers/headphones are connected")
    print("   - Check volume is not muted")
    print("   - Try: pip uninstall pyttsx3 && pip install pyttsx3")
    sys.exit(1)

# Test 5: Test VoiceInterface
print("\n5. Testing VoiceInterface class...")
try:
    from modules.voice import VoiceInterface
    
    voice = VoiceInterface()
    voice.enable()
    
    print("   Testing respond() method...")
    voice.respond("This is a test response")
    
    print("   ✅ VoiceInterface working")
except Exception as e:
    print(f"   ❌ VoiceInterface failed: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("Voice Test Complete!")
print("="*60)
print("\nIf you heard the voice, TTS is working! ✅")
print("If you didn't hear anything, check your audio settings. 🔊")
