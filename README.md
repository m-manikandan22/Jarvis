# 🤖 JARVIS - Autonomous AI System Agent

<div align="center">

**A Complete Offline AI Agent for Windows**  
*Optimized for 8GB RAM Systems | Full System Control | Voice Enabled*

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://python.org)
[![Ollama](https://img.shields.io/badge/Ollama-Powered-green)](https://ollama.com)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

</div>

---

## 🎯 What is JARVIS?

JARVIS is a **fully autonomous AI agent** that gives you **complete control** over your Windows PC through natural language commands. Unlike chatbots, JARVIS actually **executes actions** - it reads your screen, controls files, launches applications, and automates tasks.

### Key Features

✨ **True Autonomy**
- Execute system commands anywhere on your PC
- Read and write files in any directory  
- Launch and control applications
- Full mouse and keyboard automation

👁️ **Vision Capabilities**
- Screenshot capture
- OCR text extraction from screen
- Screen position automation

🎤 **Voice Interface**
- Hands-free operation with speech recognition
- Natural voice responses
- Push-to-talk or wake word activation

🧠 **Offline-First Architecture**
- Runs 100% offline (no cloud required)
- Uses Phi-3 Mini (3.8B parameters)
- Memory optimized: <4GB RAM usage

🛡️ **Safety Built-In**
- Confirmation required for dangerous operations
- Blocked dangerous commands
- Emergency stop (move mouse to corner)

---

## 🚀 Quick Start

### Prerequisites

- **OS**: Windows 10/11
- **RAM**: 8 GB (JARVIS uses <4GB)
- **Storage**: ~10 GB free
- **Python**: 3.10 or 3.11

### Installation (5 Minutes)

1. **Install Ollama**
   ```cmd
   # Download from: https://ollama.com/download
   # Then pull the model:
   ollama pull phi3:mini
   ```

2. **Install Tesseract OCR**
   ```cmd
   # Download from: https://github.com/UB-Mannheim/tesseract/wiki
   # Run the installer (note installation path)
   ```

3. **Install Python Dependencies**
   ```cmd
   cd C:\Users\ELCOT\Documents\Jarvis
   pip install -r requirements.txt
   ```

4. **Launch JARVIS**
   ```cmd
   python main.py
   ```

📖 **Full setup guide**: See [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md)

---

## 💬 Usage Examples

### Basic Commands

```
YOU: what time is it?
JARVIS: ✅ Current Time: 2026-02-10 14:05:00

YOU: create file hello.txt on Desktop with content Hello World
JARVIS: ✅ File created: C:\Users\ELCOT\Desktop\hello.txt

YOU: open notepad
JARVIS: ✅ Launched: notepad

YOU: read screen text
JARVIS: ✅ [OCR text from your screen]
```

### Advanced Commands

```
YOU: search for *.py files in Documents
JARVIS: ✅ Found 47 files matching '*.py'
  - C:\Users\ELCOT\Documents\project\main.py
  - C:\Users\ELCOT\Documents\utils\helper.py
  ...

YOU: list files in Downloads folder
JARVIS: ⚠️ CONFIRMATION REQUIRED
      Tool: execute_command
      Args: dir C:\Users\ELCOT\Downloads
      Execute this action? (y/n): y
JARVIS: ✅ [Directory listing]
```

### Voice Mode

```
YOU: voice on
JARVIS: Voice mode enabled

🎤 [Speak]: "What's my CPU usage?"
JARVIS: 🔊 "CPU usage is at 23 percent"

YOU: voice off
JARVIS: Voice mode disabled
```

---

## 🏗️ Architecture

JARVIS uses a **Brain-Body Split** architecture optimized for low RAM:

```
┌─────────────────────────────────────────────┐
│              USER INPUT                      │
│         (Voice or Text)                      │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────────┐
│         🧠 BRAIN (Phi-3 Mini)                │
│  • Understands intent                        │
│  • Outputs JSON commands ONLY                │
│  • No conversations or explanations          │
│  • Memory: ~2-3GB                            │
└──────────────┬───────────────────────────────┘
               │ JSON: {"tool": "...", "args": {...}}
               ▼
┌──────────────────────────────────────────────┐
│         🦾 BODY (Python)                     │
│  • Parses JSON commands                      │
│  • Executes via skills module                │
│  • Handles all heavy operations              │
│  • Memory: <1GB                              │
└──────────────┬───────────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────────┐
│    🛠️ SKILLS (Screen, Files, System)        │
│  • Screenshot & OCR                          │
│  • File read/write/search                    │
│  • Launch apps, execute commands             │
│  • Get system stats                          │
└──────────────┬───────────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────────┐
│         💬 RESPONSE                          │
│    (Console + Optional Voice)                │
└──────────────────────────────────────────────┘
```

**Total Memory Usage**: ~3-4GB (within 8GB constraint)

---

## 📁 Project Structure

```
Jarvis/
├── main.py                    # Main execution loop
├── brain.py                   # LLM wrapper (JSON-only output)
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── SETUP_INSTRUCTIONS.md      # Detailed setup guide
├── README.md                  # This file
│
├── modules/
│   ├── __init__.py
│   ├── skills.py              # All tool implementations
│   └── voice.py               # STT/TTS interface
│
├── core/                      # (Existing) Agent framework
├── tools/                     # (Existing) Tool definitions
├── rag/                       # (Existing) Document intelligence
└── utils/                     # (Existing) Utilities
```

---

## 🛠️ Available Tools

### 📸 Screen Control
| Tool | Description |
|------|-------------|
| `screenshot` | Capture current screen |
| `read_screen_text` | Extract text using OCR |
| `click_at(x, y)` | Click at coordinates |
| `type_text(text)` | Type using keyboard |
| `move_mouse(x, y)` | Move mouse cursor |

### 📁 File System
| Tool | Description |
|------|-------------|
| `file_read(path)` | Read file contents |
| `file_write(path, content)` | Create/write file |
| `file_delete(path)` | Delete file (with confirmation) |
| `file_search(dir, pattern)` | Search for files |
| `folder_create(path)` | Create directory |

### ⚙️ System Control
| Tool | Description |
|------|-------------|
| `launch_app(name)` | Open application |
| `execute_command(cmd)` | Run terminal command |
| `get_system_stats()` | Get time, battery, CPU, memory |
| `kill_process(name)` | Stop process (with confirmation) |

### 💬 Response
| Tool | Description |
|------|-------------|
| `respond(message)` | Answer questions |

---

## ⚙️ Configuration

All settings in `config.py`:

```python
# Brain Model
BRAIN_MODEL = "phi3:mini"  # Change to "mistral:7b-instruct" for better quality

# Voice Settings
VOICE_ENABLED = False       # Enable voice mode by default
STT_ENGINE = "google"       # Options: google, sphinx, whisper
TTS_ENGINE = "pyttsx3"      # Robotic but fast

# Safety
REQUIRE_CONFIRMATION = True  # Confirm dangerous operations

# Memory
MAX_RAM_MB = 4000           # Target max RAM usage
MONITOR_MEMORY = True       # Show memory warnings
```

---

## 🔒 Safety Features

JARVIS includes multiple safety layers:

1. **Confirmation Required**
   - File deletion
   - Command execution
   - Process termination

2. **Blocked Commands**
   - `format c:`
   - `del /f /s /q c:\*`
   - Other destructive operations

3. **Emergency Stop**
   - Move mouse to top-left corner to halt automation

4. **Transparency**
   - Shows proposed action before execution
   - User must approve

---

## 🎤 Voice Commands

Enable voice mode:
```
YOU: voice on
```

Then speak naturally:
- "What time is it?"
- "Create a file on desktop"
- "Open notepad"
- "Read screen text"

Disable voice:
```
YOU: voice off
```

---

## 🐛 Troubleshooting

### Common Issues

**"No suitable models found"**
```cmd
ollama pull phi3:mini
```

**"Tesseract OCR not found"**
- Install from: https://github.com/UB-Mannheim/tesseract/wiki
- Update path in `config.py`

**"PyAudio installation failed"**
- Download wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
- Install: `pip install PyAudio‑0.2.14‑cp311‑cp311‑win_amd64.whl`

**Voice not working**
- Check microphone permissions
- Try: `python modules\voice.py`

📖 **Full troubleshooting**: See [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md#troubleshooting)

---

## 📊 Performance

Tested on Ryzen 3, 8GB RAM:

| Metric | Value |
|--------|-------|
| **RAM Usage** | ~3-4 GB |
| **CPU Usage** | 20-40% during inference |
| **Response Time** | 1-3 seconds |
| **Startup Time** | 5-10 seconds |

### Optimization Tips

1. **Use Phi-3 Mini** (not Mistral 7B) for lower RAM
2. **Disable voice** if not needed
3. **Don't install Whisper** (saves 1-2GB)
4. **Close other apps** before running JARVIS

---

## 🚧 Limitations

- **Windows Only** (uses Windows-specific commands)
- **CPU Inference** (no GPU acceleration)
- **OCR vs Vision**: Reads text but doesn't "understand" images
- **Voice Quality**: pyttsx3 is robotic (but fast and offline)
- **Internet**: Some STT engines require connection

---

## 🔮 Future Enhancements

- [ ] Linux support
- [ ] Better TTS (Piper integration)
- [ ] Vision model (when RAM allows)
- [ ] Web scraping tools
- [ ] Email automation
- [ ] Calendar integration
- [ ] Task scheduling

---

## 📜 License

MIT License - Feel free to use and modify!

---

## 🙏 Acknowledgments

Built with:
- [Ollama](https://ollama.com) - Local LLM runtime
- [Phi-3 Mini](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct) - Microsoft's efficient LLM
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) - Open source OCR
- [PyAutoGUI](https://pyautogui.readthedocs.io/) - GUI automation
- [pyttsx3](https://pyttsx3.readthedocs.io/) - Text-to-speech

---

## 💡 Tips

- **Be specific** with commands: "create file test.txt on Desktop" works better than "make a file"
- **Use full paths** or shortcuts: "Desktop", "Documents", "Downloads"
- **Watch confirmations**: Review dangerous operations before approving
- **Try help**: Type `help` to see all available commands
- **Debug mode**: Set `DEBUG_MODE = True` in `config.py` to see raw brain output

---

<div align="center">

**Built for autonomous AI agents on consumer hardware** 🚀

*If you found this useful, give it a ⭐️*

</div>
