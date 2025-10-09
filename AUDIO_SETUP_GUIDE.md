# 🎵 Audio Setup Guide - Background Music for Reels

## 🎯 Overview

Your AI Reel Generator now supports **background music and environment sounds**! Videos will automatically have ambient music based on their theme.

---

## 🚀 Quick Setup (3 Steps)

### Step 1: Create Audio Folder
The folder is already created at:
```
media/audio/music/
```

### Step 2: Download Free Music
Get royalty-free music from these sources:

#### **Option A: YouTube Audio Library** (Recommended)
1. Go to: https://studio.youtube.com/
2. Click "Audio Library" in left menu
3. Filter by:
   - **Genre:** Ambient, Cinematic, Electronic, etc.
   - **Mood:** Calm, Happy, Epic, etc.
   - **Duration:** 30-60 seconds
4. Download MP3 files

#### **Option B: Pixabay Music** (No Attribution Required)
1. Go to: https://pixabay.com/music/
2. Search for themes: "ambient", "space", "forest", "electronic"
3. Download MP3 files
4. **100% Free** - No attribution needed!

#### **Option C: Free Music Archive**
1. Go to: https://freemusicarchive.org/
2. Filter by license: "CC0" (Public Domain)
3. Download MP3 files

#### **Option D: Incompetech**
1. Go to: https://incompetech.com/music/
2. Browse by genre
3. Download MP3 files
4. Attribution required (auto-added in description)

### Step 3: Add Music Files
Copy MP3 files to `media/audio/music/` folder:

```
media/audio/music/
├── space_ambient.mp3
├── forest_calm.mp3
├── underwater_peaceful.mp3
├── cyberpunk_electronic.mp3
├── adventure_epic.mp3
└── fantasy_orchestral.mp3
```

**Naming Convention:**
- Use theme keywords in filename: `space`, `forest`, `underwater`, `cyber`, etc.
- System will auto-match music to video theme

---

## 🎨 Theme-Based Music Mapping

The system automatically selects music based on video theme:

| Theme Keywords | Music Style | Example Filename |
|----------------|-------------|------------------|
| space, galaxy, cosmic | Ambient, Electronic | `space_ambient.mp3` |
| underwater, ocean, sea | Calm, Ambient | `underwater_calm.mp3` |
| forest, jungle, nature | Acoustic, Nature | `forest_nature.mp3` |
| cyberpunk, futuristic | Electronic, Synthwave | `cyberpunk_synth.mp3` |
| adventure, epic | Cinematic, Epic | `adventure_epic.mp3` |
| fantasy, magical | Orchestral, Magical | `fantasy_orchestral.mp3` |
| desert, sand | Ethnic, Ambient | `desert_ethnic.mp3` |
| arctic, ice, snow | Ambient, Calm | `arctic_ambient.mp3` |
| medieval, castle | Folk, Orchestral | `medieval_folk.mp3` |
| tropical, beach | Upbeat, Happy | `tropical_upbeat.mp3` |

---

## 🎵 Recommended Music Tracks

### **For Space Themes:**
- Search: "ambient space", "cosmic atmosphere", "sci-fi background"
- Duration: 30-60 seconds
- Mood: Mysterious, Atmospheric

### **For Underwater Themes:**
- Search: "underwater ambient", "ocean calm", "deep sea"
- Duration: 30-60 seconds
- Mood: Calm, Peaceful

### **For Forest Themes:**
- Search: "forest ambient", "nature sounds", "woodland"
- Duration: 30-60 seconds
- Mood: Calm, Natural

### **For Cyberpunk Themes:**
- Search: "cyberpunk", "synthwave", "electronic futuristic"
- Duration: 30-60 seconds
- Mood: Energetic, Electronic

### **For Adventure Themes:**
- Search: "epic cinematic", "adventure music", "heroic"
- Duration: 30-60 seconds
- Mood: Epic, Uplifting

---

## ⚙️ How It Works

### **Automatic Audio Addition:**

1. **Video is Generated:**
   ```
   AI creates video → Saved as reel_123.mp4
   ```

2. **System Checks for Music:**
   ```
   Theme: "Space adventure"
   → Looks for: space*.mp3, cosmic*.mp3, ambient*.mp3
   → Finds: space_ambient.mp3
   ```

3. **Audio is Added:**
   ```
   - Loads music file
   - Loops if needed (to match video length)
   - Adjusts volume (30% by default)
   - Adds fade in/out (2 seconds)
   - Combines with video
   → Saves as: reel_123_with_audio.mp4
   ```

4. **Final Video:**
   ```
   ✓ Video with background music
   ✓ Smooth fade in/out
   ✓ Perfect loop if music is shorter
   ```

---

## 🎛️ Customization

### **Adjust Music Volume:**

Edit `generator/services/audio_manager.py`:

```python
# Change music volume (0.0 to 1.0)
music_volume=0.3  # 30% volume (default)
music_volume=0.5  # 50% volume (louder)
music_volume=0.1  # 10% volume (quieter)
```

### **Change Fade Duration:**

```python
# Fade in/out duration
music = music.audio_fadein(2)   # 2 seconds (default)
music = music.audio_fadeout(2)  # 2 seconds (default)

# Longer fades
music = music.audio_fadein(3).audio_fadeout(3)  # 3 seconds
```

### **Disable Audio:**

Comment out in `video_compiler.py`:

```python
# # Add background audio if available
# theme = scenes[0].get('theme', '') if scenes else ''
# video_with_audio = self.audio_manager.add_audio_to_video(
#     str(output_path),
#     theme=theme,
#     music_volume=0.3
# )
```

---

## 🎼 Advanced: AI-Generated Music

### **Option 1: Suno API** (Coming Soon)
```python
# Generate music with AI
from suno import SunoAPI

suno = SunoAPI(api_key='your_key')
music = suno.generate(
    prompt="ambient space music, calm, atmospheric",
    duration=36
)
```

### **Option 2: MusicGen** (Meta's AI)
```python
# Local AI music generation
from audiocraft.models import MusicGen

model = MusicGen.get_pretrained('facebook/musicgen-small')
music = model.generate(
    descriptions=["ambient space music"],
    duration=36
)
```

---

## 📊 File Requirements

### **Audio Format:**
- ✅ **MP3** (recommended)
- ✅ **WAV** (higher quality, larger file)
- ✅ **M4A** (Apple format)

### **Quality:**
- **Bitrate:** 128 kbps or higher
- **Sample Rate:** 44.1 kHz
- **Channels:** Stereo or Mono

### **Duration:**
- **Minimum:** 10 seconds
- **Recommended:** 30-60 seconds
- **Maximum:** Any (will be looped/trimmed)

---

## 🐛 Troubleshooting

### **Issue: "No music found"**
**Solution:**
1. Check files are in `media/audio/music/`
2. Check file format is MP3/WAV
3. Check filename contains theme keyword

### **Issue: "Audio not added to video"**
**Solution:**
1. Check FFmpeg is installed
2. Check music file is not corrupted
3. Check video file has write permissions

### **Issue: "Music too loud/quiet"**
**Solution:**
Adjust `music_volume` parameter:
```python
music_volume=0.2  # Quieter
music_volume=0.5  # Louder
```

### **Issue: "Music doesn't match theme"**
**Solution:**
Rename music file to include theme keyword:
```
ambient.mp3 → space_ambient.mp3
```

---

## 📝 Quick Reference

### **Add Music to Existing Video:**
```python
from generator.services.audio_manager import add_audio_to_reel

# Add audio to a video
new_path = add_audio_to_reel(
    'media/videos/reel_123.mp4',
    theme='space adventure',
    music_volume=0.3
)
```

### **Test Audio System:**
```bash
python -c "from generator.services.audio_manager import AudioManager; AudioManager()"
```

---

## 🎯 Best Practices

1. ✅ **Use Royalty-Free Music** - Avoid copyright issues
2. ✅ **Match Theme** - Name files with theme keywords
3. ✅ **Keep Files Short** - 30-60 seconds is ideal
4. ✅ **Test Volume** - Ensure music doesn't overpower
5. ✅ **Add Variety** - Multiple tracks per theme
6. ✅ **Check Licenses** - Some require attribution

---

## 📚 Free Music Resources

### **No Attribution Required:**
- ✅ [Pixabay Music](https://pixabay.com/music/)
- ✅ [YouTube Audio Library](https://studio.youtube.com/)
- ✅ [Free Music Archive (CC0)](https://freemusicarchive.org/)

### **Attribution Required:**
- [Incompetech](https://incompetech.com/)
- [Bensound](https://www.bensound.com/)
- [Purple Planet](https://www.purple-planet.com/)

### **Paid (High Quality):**
- [Epidemic Sound](https://www.epidemicsound.com/)
- [Artlist](https://artlist.io/)
- [AudioJungle](https://audiojungle.net/)

---

## ✅ Setup Checklist

- [ ] Created `media/audio/music/` folder
- [ ] Downloaded royalty-free music
- [ ] Renamed files with theme keywords
- [ ] Tested with a video generation
- [ ] Adjusted volume if needed
- [ ] Added multiple tracks for variety

---

## 🎉 You're All Set!

Your videos will now have **professional background music** automatically! 🎵

**Next Steps:**
1. Download 5-10 music tracks
2. Add them to `media/audio/music/`
3. Generate a reel and enjoy the music!

**Example:**
```bash
python automation/auto_reel_generator.py --theme "Space adventure"
# Video will have space-themed ambient music! 🚀
```
