# JARVIS Quick Start Guide

## ⚠️ IMPORTANT: Before Running JARVIS

### 1. Start Ollama Service

**JARVIS REQUIRES Ollama to be running!**

#### Step 1: Open a NEW terminal/command prompt
```cmd
# Press Win+R, type "cmd", press Enter
```

#### Step 2: Start Ollama service
```cmd
ollama serve
```

**Leave this terminal open!** You should see:
```
Ollama is running
```

#### Step 3: In ANOTHER terminal, run JARVIS
```cmd
cd C:\Users\ELCOT\Documents\Jarvis
python main.py
```

---

## ✅ Quick Test

Once JARVIS starts, try:
```
YOU: hi
JARVIS: Hello! I'm JARVIS. How can I help you today?

YOU: what time is it?
JARVIS: [Shows current time and system stats]

YOU: what is the weather in Hosur?
🌐 [INFO] Going online to search for: weather in Hosur
JARVIS: [Shows weather information]
```

---

## Common Issues

### "Failed to connect to Ollama"
**Solution**: Ollama is not running!
1. Open a separate terminal
2. Run: `ollama serve`
3. Keep it running
4. Start JARVIS in another terminal

### "Model 'phi3:mini' not found"
**Solution**: Download the model first
```cmd
ollama pull phi3:mini
```

### Slow responses (3-10 seconds)
**This is NORMAL!** JARVIS is running a 3.8B parameter AI model on your CPU.
- First response: ~10 seconds (model loading)
- Subsequent responses: ~3-5 seconds
- This keeps everything private and offline!

---

## Why Responses Are Slow

**JARVIS runs 100% locally on your CPU:**
- ✅ Complete privacy (no data sent to cloud)
- ✅ Works offline
- ❌ Slower than cloud APIs

**Performance:**
- Ryzen 3 CPU: ~3-10 seconds per response
- Phi-3 Mini: 3.8 billion parameters processing
- This is NORMAL for local AI!

**To speed up (future):**
- Add a GPU (10x faster)
- Use smaller model (less capable)
- Use cloud API (loses privacy)

---

## Full Workflow

```
Terminal 1:
C:\> ollama serve
[Ollama is running]

Terminal 2:
C:\> cd C:\Users\ELCOT\Documents\Jarvis
C:\Users\ELCOT\Documents\Jarvis> python main.py

[JARVIS starts]
YOU: help
[Shows commands]

YOU: what is your name?
JARVIS: I am JARVIS - Just A Rather Very Intelligent System...

YOU: exit
[Shutdown]
```

---

## Need Help?

See `SETUP_INSTRUCTIONS.md` for full installation guide.
See `README.md` for complete documentation.

**Remember**: ALWAYS start Ollama first (`ollama serve`) in a separate terminal!
