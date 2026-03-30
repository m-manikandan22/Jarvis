# How to Get Better Web Search Results - Google Custom Search API Setup

## Smart Search Hierarchy

JARVIS uses this intelligent search strategy:

```
1. LLM (Phi-3) → Can I answer this confidently?
   ├─ YES → Use respond tool
   └─ NO → Go to step 2

2. DuckDuckGo (FREE) → Is query generic/simple?
   ├─ Generic query (no "latest", "today", etc.)
   ├─ Simple facts
   └─ If good results → DONE ✅
   
3. Google Custom Search API → If ANY of these:
   ├─ Query has: "latest", "today", "recent", "2025", "2026"
   ├─ DuckDuckGo returned no/weak results
   ├─ Time-sensitive information needed
   └─ News, statistics, research queries
```

---

## Setup: Google Custom Search API

### ✅ Your Search Engine is Already Set Up!

Your Custom Search Engine ID: **60b233c2047a14e6d**

Now you just need to get the API key.

---

### Step 1: Create Google Cloud Project (FREE)

1. Go to: https://console.cloud.google.com/
2. Sign in with Google account
3. Click **"Select a project"** → **"New Project"**
4. Name it **"JARVIS Search"** (or any name)
5. Click **Create**

---

### Step 2: Enable Custom Search API

1. In the Cloud Console, go to **"APIs & Services"** → **"Library"**
2. Search for **"Custom Search API"**
3. Click on it → Click **"Enable"**
4. Wait ~30 seconds for activation

---

### Step 3: Create API Key

1. Go to **"APIs & Services"** → **"Credentials"**
2. Click **"Create Credentials"** → **"API key"**
3. Copy the API key (starts with `AIza...`)
4. (Optional) Click **"Restrict Key"** → Select **"Custom Search API"** for security

---

### Step 4: Configure JARVIS

**Option A: Environment Variable (Recommended)**
```cmd
set GOOGLE_API_KEY=AIzaSyD...your_key_here
python main.py
```

**Option B: Edit config.py**
```python
# In config.py, find this line and paste your API key:
GOOGLE_API_KEY = "AIzaSyD...your_key_here"
```

---

## Test It!

### Generic Query (Uses DuckDuckGo):
```
YOU: what is the capital of France?
✅ Answer: The capital of France is Paris.
_Source: DuckDuckGo_
```

### Time-Sensitive Query (Uses Google API):
```
YOU: when will Jananayagan movie release?
🌐 [INFO] Going online to search for: Jananayagan movie release

**Search Results** (via Google):
1. **Jananayagan Tamil Movie Release Date 2026**
   Jananayagan starring... is scheduled to release on...
   Source: https://...

✅ Found current information
```

---

## Free Tier Limits

**Google Custom Search API (Free Tier):**
- **100 searches/day**: FREE forever
- **10,000 searches/month max**: $5 per 1000 after that
- No credit card required for free tier

**For most users, 100/day is plenty!**

---

## Keywords That Trigger Google (Instead of DuckDuckGo)

- `latest`, `today`, `now`, `recent`, `current`
- `this week`, `this month`
- `2025`, `2026` (current year)
- `news`, `breaking`, `yesterday`
- `just`, `upcoming`

**Examples:**
- ❌ DDG: "what is Python" (generic)
- ✅ Google: "latest Python version 2026" (time-sensitive)
- ❌ DDG: "who is Rajinikanth" (general knowledge)
- ✅ Google: "Rajinikanth latest movie news" (recent info)

---

## Troubleshooting

### "Google API key invalid" (401 error)
- Check you copied the full key (starts with `AIza...`)
- Make sure Custom Search API is **enabled**
- Wait 2-3 minutes after creating key

### "Quota exceeded" (403 error)
- No results? You've used 100 searches today
- Wait until tomorrow (resets daily)
- Or upgrade to paid tier ($5/1000 after free tier)

### Still using DuckDuckGo only?
- Check: `echo %GOOGLE_API_KEY%` (should show your key)
- Or check config.py has correct key
- Restart JARVIS after setting environment variable

### DuckDuckGo returns weak results but Google not used?
- This is by design! Google only triggers for time-sensitive queries
- Add "latest" or "recent" to your query to force Google

---

## Cost Estimate

**Typical usage:**
- 20 searches/day = Weather, news, movie info
- **FREE** (under 100/day limit)

**Heavy usage:**
- 150 searches/day = 4500/month
- **Cost**: ~$22/month (after free 3000)

**Most users stay in free tier!**

---

## Without Google API?

JARVIS works fine with just DuckDuckGo (free). You'll get:
- ✅ General knowledge
- ✅ Weather
- ✅ Basic facts
- ❌ Limited results for very recent info

**Google API recommended for time-sensitive queries!**
