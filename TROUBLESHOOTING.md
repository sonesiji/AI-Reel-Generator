# 🔧 Troubleshooting Guide

## Common Issues & Solutions

### ❌ "No valid images to compile"

**Cause:** Images failed to generate or download

**Solutions:**

1. **Check if you have a Hugging Face API key:**
   ```env
   # Add to .env file
   HUGGINGFACE_API_KEY=hf_your_token_here
   ```
   Get free key: https://huggingface.co/settings/tokens

2. **Check internet connection:**
   - System needs internet to download images from Unsplash
   - Test: Open https://source.unsplash.com/800x600/?nature in browser

3. **Check media folder permissions:**
   - Make sure `media/images/` folder exists
   - Check if files are being created in `media/images/`

4. **View console logs:**
   - Look for error messages in the terminal
   - Check which image service is being used

### ❌ "ImageMagick not found" (FIXED)

**Status:** ✅ Fixed! System now uses PIL instead of ImageMagick

**What was done:**
- Removed ImageMagick dependency
- Text overlays now use PIL (built-in)
- No additional software needed

### ❌ "FFmpeg not found"

**Cause:** FFmpeg not installed or not in PATH

**Solution:**

**Windows:**
1. Download FFmpeg: https://www.gyan.dev/ffmpeg/builds/
2. Extract to `C:\ffmpeg`
3. Add to PATH:
   - Search "Environment Variables" in Windows
   - Edit "Path" variable
   - Add `C:\ffmpeg\bin`
4. Restart terminal and test: `ffmpeg -version`

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

### ❌ "Model is loading" (Hugging Face)

**Cause:** Hugging Face model needs to wake up

**Solution:**
- **Wait 20-30 seconds** and try again
- Models sleep when not used
- System will automatically try next model
- Or fallback to Unsplash photos

### ❌ "Rate limit exceeded"

**Cause:** Too many requests to free API

**Solutions:**

1. **Wait a few minutes** - limits reset quickly
2. **Use different API:**
   - Switch between Hugging Face models
   - Use Unsplash (no limits for basic use)
3. **Spread out requests** - don't create many reels at once

### ❌ "Invalid API key"

**Cause:** Wrong or missing API key

**Solution:**

1. **Check .env file:**
   ```env
   HUGGINGFACE_API_KEY=hf_...
   ```

2. **Verify key format:**
   - Hugging Face keys start with `hf_`
   - OpenAI keys start with `sk-`

3. **Regenerate key:**
   - Go to https://huggingface.co/settings/tokens
   - Create new token
   - Copy and paste into `.env`

4. **Restart server** after changing `.env`

### ❌ Video plays but no text visible

**Cause:** Font not found or text overlay failed

**Solution:**
- System will still work, just without text
- Text is added using PIL
- If font fails, uses default font
- Video still compiles successfully

### ❌ "Server won't start"

**Cause:** Port already in use or missing dependencies

**Solutions:**

1. **Check if port 8000 is in use:**
   ```bash
   # Try different port
   python manage.py runserver 8080
   ```

2. **Reinstall dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Check for errors:**
   ```bash
   python manage.py check
   ```

### ❌ "Module not found" errors

**Cause:** Missing Python packages

**Solution:**
```bash
# Reinstall all dependencies
pip install -r requirements.txt

# Or install specific package
pip install pillow
pip install moviepy
pip install requests
```

### ❌ Images are random/not matching story

**Cause:** Using Unsplash without Hugging Face API

**Solution:**
- **Get Hugging Face API key** for AI-generated images
- Free signup: https://huggingface.co/join
- Add to `.env`: `HUGGINGFACE_API_KEY=hf_...`
- Restart server

**Why:** Unsplash provides stock photos based on keywords, not custom AI generation

### ❌ Story is generic/template-based

**Cause:** No Hugging Face API key

**Solution:**
- **Get Hugging Face API key** for AI-generated stories
- Free signup: https://huggingface.co/join
- Add to `.env`: `HUGGINGFACE_API_KEY=hf_...`
- Restart server

### ❌ Video compilation is slow

**Normal behavior:**
- Image generation: 30-60 seconds (with AI)
- Video compilation: 20-40 seconds
- Total: 3-5 minutes per reel

**To speed up:**
- Use Unsplash (faster than AI generation)
- Reduce number of scenes (edit story_generator.py)
- Use faster computer/more RAM

## 🔍 Debugging Steps

### 1. Check System Status

```bash
# Test Python
python --version

# Test Django
python manage.py check

# Test dependencies
pip list | grep -E "Django|Pillow|moviepy|requests"
```

### 2. Check File Structure

```
Ai_Reel_Project/
├── media/
│   ├── images/     ← Should exist
│   └── videos/     ← Should exist
├── .env            ← Should exist
└── db.sqlite3      ← Should exist
```

### 3. Check Logs

Look in terminal for:
- ✓ Success messages
- ⚠ Warning messages
- ✗ Error messages

### 4. Test Image Download

```python
# Test in Python console
import requests
url = "https://source.unsplash.com/800x600/?nature"
response = requests.get(url)
print(response.status_code)  # Should be 200
```

### 5. Check Database

```bash
python manage.py shell
```

```python
from generator.models import Story, Scene, Reel

# Check latest story
story = Story.objects.last()
print(f"Status: {story.status}")
print(f"Scenes: {story.scenes.count()}")

# Check scenes
for scene in story.scenes.all():
    print(f"Scene {scene.scene_number}: {scene.image_path}")
```

## 📞 Still Having Issues?

### Check These Files:

1. **README.md** - Full documentation
2. **FREE_SETUP.md** - Free API setup
3. **HUGGINGFACE_SETUP.md** - Hugging Face guide
4. **QUICKSTART.md** - Quick start guide

### Common Fixes:

```bash
# Full reset
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

# Clear old media files
# Delete contents of media/images/ and media/videos/

# Restart fresh
# Stop server (Ctrl+C)
# Start server again
```

## ✅ System Working Correctly When:

- ✓ Server starts without errors
- ✓ Homepage loads at http://127.0.0.1:8000/
- ✓ Can enter theme and click "Create My Reel"
- ✓ Status section appears
- ✓ Story is generated
- ✓ Images appear (stock photos or AI-generated)
- ✓ Video compiles successfully
- ✓ Can watch and download video

---

**Most issues are solved by:**
1. Getting a free Hugging Face API key
2. Ensuring FFmpeg is installed
3. Restarting the server
4. Checking internet connection

**Happy creating! 🎬✨**
