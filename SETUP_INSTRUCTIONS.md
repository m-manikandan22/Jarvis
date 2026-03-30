# JARVIS AI - Complete Setup Instructions

## Prerequisites

Your system:
- **OS**: Windows 10/11
- **RAM**: 8 GB (JARVIS uses <4GB)
- **CPU**: Ryzen 3 or better
- **Storage**: ~10 GB free space (for models and dependencies)

---

## Step 1: Install Python

1. Download Python 3.10 or 3.11 from: https://www.python.org/downloads/
2. **IMPORTANT**: During installation, check "Add Python to PATH"
3. Verify installation:
   ```cmd
   python --version
   ```

---

## Step 2: Install Ollama

Ollama runs the AI brain (Phi-3 Mini model).

1. Download Ollama for Windows: https://ollama.com/download
2. Install the executable
3. Verify installation:
   ```cmd
   ollama --version
   ```

4. Pull the Phi-3 Mini model:
   ```cmd
   ollama pull phi3:mini
   ```
   This downloads ~2.3GB. It may take 5-15 minutes depending on your internet speed.

5. **Optional**: If phi3:mini doesn't work, try alternatives:
   ```cmd
   ollama pull mistral:7b-instruct
   ```

---

## Step 3: Install Tesseract OCR

Tesseract enables JARVIS to read text from your screen.

1. Download Tesseract for Windows:  
   https://github.com/UB-Mannheim/tesseract/wiki

2. Run the installer (choose the latest version)

3. **IMPORTANT**: During installation, note the installation path:
   - Default: `C:\Program Files\Tesseract-OCR\tesseract.exe`

4. Add Tesseract to PATH (optional but recommended):
   - Right-click "This PC" → Properties → Advanced System Settings
   - Environment Variables → System Variables → Path → Edit
   - Add: `C:\Program Files\Tesseract-OCR`

5. Verify installation:
   ```cmd
   tesseract --version
   ```

---

## Step 4: Install Python Dependencies

1. Open Command Prompt or PowerShell

2. Navigate to JARVIS directory:
   ```cmd
   cd C:\Users\ELCOT\Documents\Jarvis
   ```

3. Install core dependencies:
   ```cmd
   pip install -r requirements.txt
   ```

4. **Optional**: For better voice recognition, install Whisper:
   ```cmd
   pip install openai-whisper
   ```
   **Warning**: Whisper models are 500MB-1.5GB and require more RAM.

---

## Step 5: Configure JARVIS

1. Open `config.py` in a text editor

2. Verify Tesseract path:
   ```python
   TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
   ```
   If your installation path is different, update this line.

3. **Optional**: Enable voice mode by default:
   ```python
   VOICE_ENABLED = True
   ```

4. **Optional**: Choose your STT engine:
   ```python
   STT_ENGINE = "google"  # Options: "google", "sphinx", "whisper"
   ```
   - `google`: Best accuracy, requires internet
   - `sphinx`: Offline but less accurate
   - `whisper`: Best offline (if installed), uses more RAM

---

## Step 6: Test Installation

1. Run configuration test:
   ```cmd
   python config.py
   ```
   This should show:
   ```
   ✅ All configuration checks passed
   ```

2. Test the brain:
   ```cmd
   python brain.py
   ```
   This runs several test commands to verify Ollama is working.

3. Test voice (optional):
   ```cmd
   python modules\voice.py
   ```

---

## Step 7: Launch JARVIS

```cmd
python main.py
```

You should see the JARVIS banner and a prompt:
```
YOU: 
```

### First Commands to Try

1. **System stats**:
   ```
   what time is it?
   ```

2. **Screen reading**:
   ```
   read screen text
   ```

3. **File creation**:
   ```
   create file test.txt on Desktop with content Hello JARVIS
   ```

4. **Launch app**:
   ```
   open notepad
   ```

5. **Enable voice**:
   ```
   voice on
   ```

---

## Troubleshooting

### Ollama Not Found

**Error**: `No suitable models found`

**Solution**:
1. Make sure Ollama is running (check system tray)
2. Try pulling the model again:
   ```cmd
   ollama pull phi3:mini
   ```

### Tesseract Not Found

**Error**: `Tesseract OCR not found`

**Solution**:
1. Verify Tesseract is installed:
   ```cmd
   tesseract --version
   ```
2. Update the path in `config.py`:
   ```python
   TESSERACT_PATH = r"YOUR\ACTUAL\PATH\tesseract.exe"
   ```

### PyAudio Installation Failed

**Error**: `Could not build wheels for pyaudio`

**Solution**:
1. Download pre-built wheel from:
   https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

2. Install the wheel:
   ```cmd
   pip install PyAudio‑0.2.14‑cp311‑cp311‑win_amd64.whl
   ```
   (Choose the correct version for your Python)

### Voice Not Working

**Error**: `Microphone not detected`

**Solution**:
1. Check microphone permissions in Windows Settings
2. Test microphone in Windows Sound settings
3. Try disabling and re-enabling voice mode

### Memory Issues

**Error**: System becomes slow or JARVIS crashes

**Solution**:
1. Close other applications
2. Don't use Whisper STT (stick with Google or Sphinx)
3. Reduce `MAX_RAM_MB` in `config.py`

---

## Advanced Configuration

### Change AI Model

Edit `config.py`:
```python
BRAIN_MODEL = "mistral:7b-instruct"  # or "llama3.2:latest"
```

Then pull the model:
```cmd
ollama pull mistral:7b-instruct
```

**Note**: Larger models use more RAM.

### Customize Applications

Edit `config.py` to add your applications:
```python
APPS = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "spotify": r"C:\Users\YOUR_USERNAME\AppData\Roaming\Spotify\Spotify.exe",
    # Add your apps here
}
```

### Enable Debug Mode

See raw brain output:
```python
DEBUG_MODE = True
```

### Disable Safety Confirmations

**⚠️ NOT RECOMMENDED**:
```python
REQUIRE_CONFIRMATION = False
```

---

## Performance Tips

### RAM Optimization

1. **Monitor memory usage**:
   ```python
   MONITOR_MEMORY = True
   ```

2. **Use smaller model**:
   ```cmd
   ollama pull phi3:mini
   ```

3. **Disable voice if not needed**:
   ```python
   VOICE_ENABLED = False
   ```

4. **Don't install Whisper** (uses 500MB-1.5GB)

### Speed Optimization

1. **Use SSD** for better file operations
2. **Close unnecessary apps** before running JARVIS
3. **Increase typing interval** for more reliable automation:
   ```python
   TYPING_INTERVAL = 0.1  # Slower but more accurate
   ```

---

## Usage Tips

### Commands Work Best When Specific

❌ Bad: "Do something with files"  
✅ Good: "Search for *.py files in Documents"

❌ Bad: "Open my browser"  
✅ Good: "Open Chrome"

### File Paths

Use full paths or shortcuts:
- ✅ "create file on Desktop"
- ✅ "create file C:\\Users\\ELCOT\\Desktop\\test.txt"

### Safety

- JARVIS will ask confirmation for dangerous operations
- Review the command before confirming
- Use `voice off` during sensitive operations

---

## Uninstallation

1. Delete the Jarvis folder:
   ```cmd
   rmdir /s C:\Users\ELCOT\Documents\Jarvis
   ```

2. Uninstall Ollama:
   - Settings → Apps → Ollama → Uninstall

3. Uninstall Tesseract:
   - Settings → Apps → Tesseract-OCR → Uninstall

4. Remove Python packages:
   ```cmd
   pip uninstall -r requirements.txt -y
   ```

---

## Getting Help

If you encounter issues:

1. **Check the error message** - It usually explains the problem
2. **Run diagnostic tests**:
   ```cmd
   python config.py
   python brain.py
   ```
3. **Enable debug mode** to see raw brain output
4. **Check Ollama is running** (look for icon in system tray)

---

## Next Steps

Once JARVIS is working:

1. **Explore capabilities**: Try different commands
2. **Customize**: Edit `config.py` for your preferences
3. **Add apps**: Add your favorite applications to the launcher
4. **Try voice mode**: Enable voice for hands-free control

Enjoy your autonomous AI assistant! 🚀
