"""
Voice Module - The "Ears and Mouth" of JARVIS

Provides voice interface capabilities:
- Speech-to-Text (STT): Listen to user commands
- Text-to-Speech (TTS): Speak responses
- Optimized for offline, low-RAM operation

Supports multiple engines:
- STT: Google (online), Sphinx (offline), Whisper (offline, best)
- TTS: pyttsx3 (offline, robotic), Piper (offline, better quality)
"""

import config
from typing import Optional


# =============================================
# SPEECH-TO-TEXT (STT)
# =============================================

class SpeechToText:
    """Speech-to-Text engine"""
    
    def __init__(self, engine: str = None):
        """
        Initialize STT engine
        
        Args:
            engine: STT engine to use (defaults to config.STT_ENGINE)
        """
        self.engine = engine or config.STT_ENGINE
        self.recognizer = None
        self.whisper_model = None
        
        self._initialize()
    
    def _initialize(self):
        """Initialize the selected STT engine"""
        try:
            if self.engine == "whisper":
                self._init_whisper()
            else:
                self._init_speech_recognition()
        except Exception as e:
            print(f"[!] STT initialization failed: {e}")
    
    def _init_whisper(self):
        """Initialize Whisper STT"""
        try:
            import whisper
            print(f"[Loading Whisper {config.WHISPER_MODEL} model...]")
            self.whisper_model = whisper.load_model(config.WHISPER_MODEL)
            print("[OK] Whisper loaded")
        except ImportError:
            print("[!] Whisper not installed. Run: pip install openai-whisper")
            print("[!] Falling back to SpeechRecognition")
            self._init_speech_recognition()
    
    def _init_speech_recognition(self):
        """Initialize SpeechRecognition library"""
        try:
            import speech_recognition as sr
            self.recognizer = sr.Recognizer()
            print(f"[OK] SpeechRecognition initialized ({self.engine})")
        except ImportError:
            print("[!] SpeechRecognition not installed. Run: pip install SpeechRecognition")
    
    def listen(self, timeout: int = 5) -> Optional[str]:
        """
        Listen for voice input and convert to text
        
        Args:
            timeout: Maximum seconds to wait for speech
            
        Returns:
            Recognized text or None if failed
        """
        if self.whisper_model:
            return self._listen_whisper(timeout)
        elif self.recognizer:
            return self._listen_speech_recognition(timeout)
        else:
            print("[!] No STT engine available")
            return None
    
    def _listen_whisper(self, timeout: int) -> Optional[str]:
        """Listen using Whisper"""
        try:
            import speech_recognition as sr
            
            # Still need SpeechRecognition for microphone input
            if not self.recognizer:
                self.recognizer = sr.Recognizer()
            
            with sr.Microphone() as source:
                print("🎤 Listening...")
                audio = self.recognizer.listen(source, timeout=timeout)
            
            # Save audio to temp file
            import tempfile
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
                f.write(audio.get_wav_data())
                temp_path = f.name
            
            # Transcribe with Whisper
            result = self.whisper_model.transcribe(temp_path)
            
            # Clean up temp file
            import os
            os.remove(temp_path)
            
            return result["text"].strip()
            
        except Exception as e:
            print(f"[!] Whisper listening failed: {e}")
            return None
    
    def _listen_speech_recognition(self, timeout: int) -> Optional[str]:
        """Listen using SpeechRecognition"""
        try:
            import speech_recognition as sr
            
            with sr.Microphone() as source:
                print("🎤 Listening...")
                
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen
                audio = self.recognizer.listen(source, timeout=timeout)
            
            # Recognize using selected engine
            if self.engine == "google":
                text = self.recognizer.recognize_google(audio)
            elif self.engine == "sphinx":
                text = self.recognizer.recognize_sphinx(audio)
            else:
                # Default to Google
                text = self.recognizer.recognize_google(audio)
            
            return text.strip()
            
        except sr.WaitTimeoutError:
            print("[!] Listening timeout")
            return None
        except sr.UnknownValueError:
            print("[!] Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"[!] STT service error: {e}")
            return None
        except Exception as e:
            print(f"[!] Listening failed: {e}")
            return None


# =============================================
# TEXT-TO-SPEECH (TTS)
# =============================================

class TextToSpeech:
    """Text-to-Speech engine"""
    
    def __init__(self, engine: str = None):
        """
        Initialize TTS engine
        
        Args:
            engine: TTS engine to use (defaults to config.TTS_ENGINE)
        """
        self.engine = engine or config.TTS_ENGINE
        self.tts = None
        
        self._initialize()
    
    def _initialize(self):
        """Initialize the selected TTS engine"""
        try:
            if self.engine == "pyttsx3":
                self._init_pyttsx3()
            elif self.engine == "piper":
                self._init_piper()
            else:
                print(f"[!] Unknown TTS engine: {self.engine}")
                self._init_pyttsx3()  # Fallback
        except Exception as e:
            print(f"[!] TTS initialization failed: {e}")
    
    def _init_pyttsx3(self):
        """Initialize pyttsx3 TTS"""
        try:
            import pyttsx3
            self.tts = pyttsx3.init()
            
            # Configure voice settings
            self.tts.setProperty('rate', config.TTS_RATE)
            self.tts.setProperty('volume', config.TTS_VOLUME)
            
            # Try to set to a better voice if available
            voices = self.tts.getProperty('voices')
            if voices:
                # Prefer female voice (usually index 1 on Windows)
                if len(voices) > 1:
                    self.tts.setProperty('voice', voices[1].id)
            
            print("[OK] pyttsx3 TTS initialized")
            
        except ImportError:
            print("[!] pyttsx3 not installed. Run: pip install pyttsx3")
        except Exception as e:
            print(f"[!] pyttsx3 init error: {e}")
    
    def _init_piper(self):
        """Initialize Piper TTS (placeholder for future implementation)"""
        print("[!] Piper TTS not yet implemented")
        print("[!] Falling back to pyttsx3")
        self._init_pyttsx3()
    
    def speak(self, text: str, wait: bool = True):
        """
        Speak text aloud
        
        Args:
            text: Text to speak
            wait: Wait for speech to complete
        """
        if not self.tts:
            print(f"[JARVIS]: {text}")
            return
        
        try:
            if self.engine == "pyttsx3":
                self.tts.say(text)
                if wait:
                    self.tts.runAndWait()
            else:
                print(f"[JARVIS]: {text}")
                
        except Exception as e:
            print(f"[!] TTS error: {e}")
            print(f"[JARVIS]: {text}")


# =============================================
# VOICE INTERFACE
# =============================================

class VoiceInterface:
    """Complete voice interface combining STT and TTS"""
    
    def __init__(self):
        """Initialize voice interface"""
        self.enabled = config.VOICE_ENABLED
        self.stt = None
        self.tts = None
        
        if self.enabled:
            self.initialize()
    
    def initialize(self):
        """Initialize STT and TTS engines"""
        print("[Initializing voice interface...]")
        self.stt = SpeechToText()
        self.tts = TextToSpeech()
        self.enabled = True
        print("[OK] Voice interface ready")
    
    def enable(self):
        """Enable voice mode"""
        if not self.stt or not self.tts:
            self.initialize()
        self.enabled = True
        self.speak("Voice mode enabled")
    
    def disable(self):
        """Disable voice mode"""
        self.enabled = False
        print("[Voice mode disabled]")
    
    def toggle(self):
        """Toggle voice mode on/off"""
        if self.enabled:
            self.disable()
        else:
            self.enable()
    
    def listen(self, timeout: int = 5) -> Optional[str]:
        """
        Listen for voice input
        
        Args:
            timeout: Maximum seconds to wait
            
        Returns:
            Recognized text or None
        """
        if not self.enabled or not self.stt:
            return None
        
        return self.stt.listen(timeout)
    
    def speak(self, text: str, wait: bool = True):
        """
        Speak text aloud
        
        Args:
            text: Text to speak
            wait: Wait for speech to complete
        """
        # Always try to speak if we have TTS initialized
        if not self.tts:
            return
        
        try:
            self.tts.speak(text, wait)
        except Exception as e:
            print(f"[!] Voice error: {e}")
    
    def respond(self, text: str):
        """
        Respond to user (print and speak if voice enabled)
        
        Args:
            text: Response text
        """
        # Print with appropriate icon
        if self.enabled and self.tts:
            # Voice mode ON - speak AND print
            print(f"🔊 [JARVIS]: {text}")
            try:
                self.speak(text)
            except Exception as e:
                print(f"[!] Voice speak error: {e}")
                print(f"[!] Falling back to text-only output")
        else:
            # Voice mode OFF - only print
            print(f"💬 [JARVIS]: {text}")


# =============================================
# WAKE WORD DETECTION (Optional)
# =============================================

def detect_wake_word(audio_text: str, wake_word: str = None) -> bool:
    """
    Check if wake word is in the audio text
    
    Args:
        audio_text: Transcribed audio text
        wake_word: Wake word to detect (defaults to config.WAKE_WORD)
        
    Returns:
        True if wake word detected
    """
    wake_word = wake_word or config.WAKE_WORD
    return wake_word.lower() in audio_text.lower()


if __name__ == "__main__":
    # Test voice interface
    print("Voice Interface Test")
    print("=" * 60)
    
    # Test TTS
    print("\nTesting Text-to-Speech...")
    tts = TextToSpeech()
    tts.speak("Hello, I am Jarvis. Voice system initialized.")
    
    # Test STT
    print("\nTesting Speech-to-Text...")
    print("Say something within 5 seconds:")
    stt = SpeechToText()
    text = stt.listen(timeout=5)
    
    if text:
        print(f"✅ You said: {text}")
        tts.speak(f"You said: {text}")
    else:
        print("❌ No speech detected")
