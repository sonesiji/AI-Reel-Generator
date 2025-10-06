# 🔧 QUICK FIX - Make Sure AI Video Works

## ✅ Step-by-Step Checklist

### 1. Verify .env File

Open `.env` and make sure it has:
```env
REPLICATE_API_TOKEN=r8_YBnLTu0YJGyAKVav0TC1GABefvsDkuV1PKg61
```

**No spaces, no quotes, just the token!**

### 2. Restart Server Completely

```bash
# Stop server (Ctrl+C)
# Then start fresh:
python manage.py runserver
```

### 3. Clear Browser Cache

- Press `Ctrl+Shift+Delete`
- Clear cache
- Or use Incognito/Private window

### 4. Create New Reel

1. Go to: http://127.0.0.1:8000/
2. Enter: **"Space adventure"**
3. Click "Create My Reel"
4. **WATCH THE CONSOLE** (terminal where server is running)

### 5. What to Look For in Console

You should see:
```
[STORY] Generating story for theme: Space adventure
[PARSER] OK Parsed scene 1
...
[PARSER] Final scene count: 7

============================================================
[AI VIDEO] GENERATING COMPLETE AI VIDEO (30-50 seconds)
============================================================

[AI VIDEO] Generating FULL AI VIDEO
[AI VIDEO] Duration: 40 seconds
```

### 6. If You See This Instead:

```
[IMAGE GENERATION] Starting for 7 scenes...
```

**Then the system is NOT using AI video mode!**

## 🔍 Troubleshooting

### Problem: Still seeing image slideshow

**Solution 1: Check Token**
```bash
python test_replicate.py
```
Should say: `[OK] Token found`

**Solution 2: Force Restart**
```bash
# Kill any Python processes
# Then:
python manage.py runserver
```

**Solution 3: Check Code**
Run this to verify:
```bash
python -c "from generator.services import AIVideoGeneratorService; s = AIVideoGeneratorService(); print('Can generate:', s.can_generate_videos())"
```
Should print: `Can generate: True`

### Problem: "Replicate module not available"

**Solution:**
```bash
pip install replicate==1.0.7
```

### Problem: Takes forever / nothing happens

**Normal!** AI video generation takes 2-3 minutes. Be patient!

## 📝 What Should Happen

### Timeline:
1. **0-5 seconds**: Story generation
2. **5-180 seconds**: AI video generation (THIS IS THE LONG PART)
3. **180-185 seconds**: Saving and finalizing

### Total Time: **~3 minutes per reel**

## 🎯 Quick Test

Run this to test if AI video works:
```bash
python test_ai_video.py
```

Wait 1-2 minutes. If it says "SUCCESS! AI Video generated!" then it works!

## 💡 If Nothing Works

Share the console output with me. Look for:
- Any error messages
- What it says after you click "Create My Reel"
- Whether it says "[AI VIDEO]" or "[IMAGE GENERATION]"

---

**The key is watching the console output!**
