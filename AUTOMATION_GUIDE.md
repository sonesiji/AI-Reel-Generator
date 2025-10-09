# 🤖 Automation Guide - AI Reel Generator

## Quick Start

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Basic Usage

#### 1. Generate Single Reel (Random Theme)
```bash
python automation/auto_reel_generator.py
```

#### 2. Generate with Specific Theme
```bash
python automation/auto_reel_generator.py --theme "Space adventure with aliens"
```

#### 3. Batch Generate Multiple Reels
```bash
# Generate 5 reels
python automation/auto_reel_generator.py --count 5

# Generate 10 reels
python automation/auto_reel_generator.py --count 10
```

---

## Social Media Auto-Posting

### Setup Required
See [SOCIAL_MEDIA_SETUP.md](SOCIAL_MEDIA_SETUP.md) for detailed setup instructions.

### Post to Instagram
```bash
python automation/auto_reel_generator.py --auto-post --platform instagram
```

### Post to YouTube
```bash
python automation/auto_reel_generator.py --auto-post --platform youtube
```

### Post to Both Platforms
```bash
python automation/auto_reel_generator.py --auto-post --platform instagram youtube
```

### Batch Generate and Post
```bash
# Generate 10 reels and post to YouTube
python automation/auto_reel_generator.py --count 10 --auto-post --platform youtube
```

---

## Command-Line Options

| Option | Description | Example |
|--------|-------------|---------|
| `--theme` | Specify theme | `--theme "Underwater city"` |
| `--count` | Number of reels | `--count 5` |
| `--auto-post` | Enable auto-posting | `--auto-post` |
| `--platform` | Social media platforms | `--platform instagram youtube` |

---

## Examples

### Example 1: Simple Generation
```bash
python automation/auto_reel_generator.py
```
**Output:**
- Generates 1 reel with random theme
- Saves to database
- No social media posting

### Example 2: Custom Theme
```bash
python automation/auto_reel_generator.py --theme "Magical forest with unicorns"
```
**Output:**
- Generates 1 reel with specified theme
- Creates story, scenes, and video
- Saves to database

### Example 3: Batch Production
```bash
python automation/auto_reel_generator.py --count 20
```
**Output:**
- Generates 20 reels with random themes
- Each reel is 36 seconds long
- All saved to database

### Example 4: Full Automation with Posting
```bash
python automation/auto_reel_generator.py --count 5 --auto-post --platform instagram youtube
```
**Output:**
- Generates 5 reels
- Posts each to Instagram Reels
- Posts each to YouTube Shorts
- Returns posting status for each

---

## Available Themes

The system includes 20+ pre-defined themes:
- Magical forest adventure
- Underwater city
- Futuristic cyberpunk city
- Space adventure
- Ancient Egyptian temple
- Steampunk airship
- Enchanted castle
- Tropical paradise
- Arctic expedition
- Desert oasis
- Jungle temple
- Floating islands
- Deep space nebula
- Medieval fantasy tavern
- Volcanic landscape
- Crystal cave
- Abandoned space station
- Coral reef ecosystem
- Mountain peak adventure
- Mystical portal

Or create your own with `--theme`!

---

## Workflow Architecture

```
┌─────────────────────────────────────────────────┐
│  1. Theme Selection (Random or Custom)          │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│  2. Story Generation                            │
│     - Create Story object                       │
│     - Generate story content                    │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│  3. Scene Creation                              │
│     - Break story into scenes                   │
│     - Generate scene descriptions               │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│  4. Image Generation                            │
│     - Generate image for each scene             │
│     - Save image paths                          │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│  5. Video Generation                            │
│     - Generate 3x 12-second clips (36s total)   │
│     - Compile into single video                 │
│     - Add audio/effects                         │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│  6. Reel Creation                               │
│     - Create Reel object                        │
│     - Link to Story                             │
│     - Mark as completed                         │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│  7. Social Media Posting (Optional)             │
│     - Upload to Instagram Reels                 │
│     - Upload to YouTube Shorts                  │
│     - Return posting status                     │
└─────────────────────────────────────────────────┘
```

---

## Scheduling Automation

### Using Cron (Linux/Mac)

Edit crontab:
```bash
crontab -e
```

Add schedule:
```bash
# Generate 1 reel every hour
0 * * * * cd /path/to/Ai_Reel_Project && python automation/auto_reel_generator.py

# Generate 5 reels every 6 hours and post to YouTube
0 */6 * * * cd /path/to/Ai_Reel_Project && python automation/auto_reel_generator.py --count 5 --auto-post --platform youtube

# Generate 1 reel daily at 9 AM and post to both platforms
0 9 * * * cd /path/to/Ai_Reel_Project && python automation/auto_reel_generator.py --auto-post --platform instagram youtube
```

### Using Task Scheduler (Windows)

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (e.g., daily at 9 AM)
4. Action: Start a program
   - Program: `python`
   - Arguments: `automation/auto_reel_generator.py --auto-post --platform youtube`
   - Start in: `C:\path\to\Ai_Reel_Project`

---

## Monitoring & Logs

### View Generated Reels
```bash
# In Django shell
python manage.py shell

from generator.models import Reel
reels = Reel.objects.filter(status='completed').order_by('-created_at')
for reel in reels[:10]:
    print(f"{reel.id}: {reel.story.title} - {reel.video_path}")
```

### Check Social Media Status
```python
# Test Instagram connection
python automation/social_media/instagram_poster.py

# Test YouTube connection
python automation/social_media/youtube_poster.py
```

---

## Troubleshooting

### "No module named 'automation'"
**Solution:** Run from project root directory
```bash
cd Ai_Reel_Project
python automation/auto_reel_generator.py
```

### "Instagram poster not configured"
**Solution:** Set up Instagram API credentials (see SOCIAL_MEDIA_SETUP.md)

### "YouTube poster not configured"
**Solution:** Set up YouTube API credentials (see SOCIAL_MEDIA_SETUP.md)

### Video generation fails
**Solution:** 
- Check Replicate API token in `.env`
- Ensure sufficient API credits
- Check internet connection

---

## Performance Tips

### Optimize Generation Speed
1. **Parallel Processing** - Generate multiple reels simultaneously
2. **Caching** - Cache generated images for similar themes
3. **Queue System** - Use Celery for background processing

### Reduce API Costs
1. **Batch Requests** - Generate multiple scenes in one request
2. **Image Reuse** - Reuse similar images across reels
3. **Local Models** - Use local AI models when possible

---

## Advanced Usage

### Custom Theme Lists
Create your own theme file:

```python
# themes.txt
Epic dragon battle in mountains
Mysterious underwater temple
Cyberpunk street market at night
Ancient wizard's library
Futuristic space colony
```

Load and use:
```python
with open('themes.txt') as f:
    themes = f.readlines()

for theme in themes:
    os.system(f'python automation/auto_reel_generator.py --theme "{theme.strip()}"')
```

### Integration with Other Services

```python
from automation.auto_reel_generator import AutoReelGenerator

generator = AutoReelGenerator()

# Generate reel
result = generator.generate_reel(
    theme="Custom theme",
    auto_post=True,
    platforms=['youtube']
)

# Use result in your app
if result['success']:
    send_notification(f"New reel posted: {result['url']}")
```

---

## For Assignment Demonstration

### Demo Script
```bash
# 1. Show single generation
python automation/auto_reel_generator.py --theme "Space exploration"

# 2. Show batch generation
python automation/auto_reel_generator.py --count 3

# 3. Show social media posting (if configured)
python automation/auto_reel_generator.py --auto-post --platform youtube

# 4. Show full automation
python automation/auto_reel_generator.py --count 2 --auto-post --platform instagram youtube
```

### What to Highlight
1. ✅ **End-to-end automation** - No manual intervention
2. ✅ **Random theme generation** - Infinite content possibilities
3. ✅ **Batch processing** - Scalable production
4. ✅ **Social media integration** - Full workflow automation
5. ✅ **Error handling** - Robust and production-ready

---

## 📊 Expected Output

```
============================================================
[AUTO] GENERATING REEL
[AUTO] Theme: Magical forest adventure with mystical creatures
============================================================

[AUTO] Step 1/4: Creating story...
[AUTO] Step 2/4: Generating story content...
[AUTO] Step 3/4: Generating scenes and images...
[AUTO] Step 4/4: Generating video...

[AI VIDEO] ========================================
[AI VIDEO] Generating 3 AI VIDEO CLIPS
[AI VIDEO] Total Duration: 36 seconds
[AI VIDEO] ========================================

[AUTO] ✓ Reel generated successfully!
[AUTO] Video: media/videos/ai_reel_123.mp4
[AUTO] Reel ID: 123

[AUTO] Posting to YouTube...
[YOUTUBE] Upload progress: 100%
[AUTO] ✓ Posted to YouTube: https://youtube.com/shorts/abc123

✓ Success! View at: http://localhost:8000/result/123/
```

---

## 🎯 Success Metrics

Track your automation performance:
- **Generation Rate:** Reels per hour
- **Success Rate:** Successful vs failed generations
- **Posting Rate:** Successfully posted vs total generated
- **API Costs:** Cost per reel
- **Processing Time:** Average time per reel

**Your automation system is production-ready and assignment-ready!** 🚀
