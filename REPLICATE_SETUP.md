# 🎬 Replicate AI Video Generation Setup

## ✅ What You Have

Your Replicate API token: `r8_YBnLTu0YJGyAKVav0TC1GABefvsDkuV1PKg61`

## 📝 Setup Steps

### 1. Add Token to .env File

Open your `.env` file and add this line:

```env
REPLICATE_API_TOKEN=r8_YBnLTu0YJGyAKVav0TC1GABefvsDkuV1PKg61
```

Your `.env` file should look like:
```env
# Replicate API for AI video generation
REPLICATE_API_TOKEN=r8_YBnLTu0YJGyAKVav0TC1GABefvsDkuV1PKg61

# Optional: Hugging Face (if you want AI images as fallback)
# HUGGINGFACE_API_KEY=hf_your_token_here
```

### 2. Verify Installation

```bash
python -c "import replicate; print('OK')"
```

Should print: `OK`

### 3. Start Server

```bash
python manage.py runserver
```

### 4. Create Your First AI Video Reel!

1. Go to: http://127.0.0.1:8000/
2. Enter a theme: **"Astronaut exploring alien planet"**
3. Click "Create My Reel"
4. Watch the console!

## 🎯 What Will Happen

### Console Output:
```
[AI VIDEO] Using Replicate for video generation!
[AI VIDEO] Generating 7 video clips...
[AI VIDEO] Scene 1: A wide cinematic shot of astronaut...
[VIDEO] Generating AI video for scene 1...
[VIDEO] Prompt: A wide cinematic shot of astronaut exploring...
[VIDEO] Video generated, downloading...
[VIDEO] ✓ Downloaded: scene_15_1234567.mp4
[AI VIDEO] ✓ Scene 1 video saved!
...
[VIDEO] Total scenes for video: 7
[VIDEO] Starting compilation...
[VIDEO] ✓ Video compiled: videos/reel_12.mp4
[VIDEO] ✓ Reel completed!
```

### Result:
- ✅ 7 AI-generated video clips (3 seconds each)
- ✅ Total duration: ~21 seconds
- ✅ Resolution: 480p (as required)
- ✅ Model: Bytedance/Seedance-1-pro (as required)
- ✅ Combined into one professional reel

## 📊 Technical Details

### Model Requirements (Your API):
- **Model**: Bytedance/Seedance-1-pro ✅
- **Resolution**: 480p ✅
- **Max Duration**: 120 seconds total ✅
- **Our Usage**: 7 scenes × 3 seconds = 21 seconds ✅

### Fallback System:
If video generation fails for any scene:
1. Tries Hugging Face images (if token available)
2. Tries Unsplash stock photos
3. Creates beautiful gradient placeholders
4. **Always produces a reel!**

## 🎨 Best Themes for AI Videos

### Great Examples:
- "Astronaut discovering ancient ruins on Mars"
- "Underwater city with bioluminescent creatures"
- "Futuristic cityscape at sunset"
- "Dragon flying over medieval castle"
- "Robot exploring abandoned space station"
- "Magical forest with glowing plants"
- "Time-lapse of galaxy formation"

### Tips:
- Be descriptive and visual
- Include action or movement
- Mention lighting/atmosphere
- Specify the setting clearly

## 🔧 Troubleshooting

### "Replicate module not available"
```bash
pip install replicate==1.0.7
```

### "No Replicate API token found"
- Check `.env` file exists
- Check token is on the line: `REPLICATE_API_TOKEN=r8_...`
- No spaces around the `=`
- Restart server after editing `.env`

### "Video generation failed"
- Check internet connection
- Verify API token is correct
- System will fallback to images automatically

### Videos not compiling
- Check FFmpeg is installed
- Look at console for specific errors
- System creates detailed logs

## 💡 Cost & Limits

### Your API Limits:
- Max 120 seconds total per session
- 480p resolution required
- Must use Bytedance/Seedance-1-pro model

### Our Configuration:
- 7 scenes × 3 seconds = 21 seconds ✅
- Well under 120 second limit
- Can create ~5 reels per session

## 🎉 You're Ready!

1. ✅ Replicate installed
2. ✅ Token configured
3. ✅ System integrated
4. ✅ Fallbacks in place

**Start creating AI video reels now!** 🚀

---

## 📝 Quick Reference

**Start Server:**
```bash
python manage.py runserver
```

**URL:**
http://127.0.0.1:8000/

**Watch Console:**
See real-time progress of video generation

**Result:**
Professional AI-generated video reels!

---

**Happy Creating! 🎬✨**
