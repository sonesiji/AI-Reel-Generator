# Social Media Auto-Posting Setup Guide

## 📱 Overview

This guide will help you set up automatic posting to:
- ✅ **Instagram Reels** (via Instagram Graph API)
- ✅ **YouTube Shorts** (via YouTube Data API v3)

---

## 🔧 Instagram Reels Setup

### Step 1: Create Facebook App

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click **"My Apps"** → **"Create App"**
3. Choose **"Business"** type
4. Fill in app details and create

### Step 2: Add Instagram Graph API

1. In your app dashboard, click **"Add Product"**
2. Find **"Instagram Graph API"** and click **"Set Up"**
3. Complete the setup wizard

### Step 3: Get Instagram Business Account

1. Convert your Instagram account to **Business Account**:
   - Instagram App → Settings → Account → Switch to Professional Account
2. Link it to a Facebook Page

### Step 4: Get Access Token

1. In Facebook App dashboard, go to **Tools** → **Graph API Explorer**
2. Select your app
3. Add permissions:
   - `instagram_basic`
   - `instagram_content_publish`
   - `pages_read_engagement`
4. Click **"Generate Access Token"**
5. Copy the token

### Step 5: Get Instagram Account ID

1. In Graph API Explorer, make this request:
   ```
   GET /me/accounts
   ```
2. Find your page ID
3. Then request:
   ```
   GET /{page-id}?fields=instagram_business_account
   ```
4. Copy the `instagram_business_account` ID

### Step 6: Add to .env

```env
INSTAGRAM_ACCESS_TOKEN=your_long_access_token_here
INSTAGRAM_ACCOUNT_ID=your_instagram_account_id_here
```

### Step 7: Test

```bash
python automation/social_media/instagram_poster.py
```

---

## 🎥 YouTube Shorts Setup

### Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click **"Create Project"**
3. Enter project name and create

### Step 2: Enable YouTube Data API v3

1. In your project, go to **"APIs & Services"** → **"Library"**
2. Search for **"YouTube Data API v3"**
3. Click **"Enable"**

### Step 3: Create OAuth 2.0 Credentials

1. Go to **"APIs & Services"** → **"Credentials"**
2. Click **"Create Credentials"** → **"OAuth client ID"**
3. Configure consent screen if prompted:
   - User type: **External**
   - Add your email as test user
4. Application type: **Desktop app**
5. Download the JSON file

### Step 4: Save Credentials

1. Rename downloaded file to `client_secrets.json`
2. Move it to your project root:
   ```
   Ai_Reel_Project/client_secrets.json
   ```

### Step 5: Authenticate

```bash
python automation/social_media/youtube_poster.py
```

This will:
1. Open browser for OAuth
2. Ask you to sign in to Google
3. Grant permissions
4. Save token to `youtube_token.pickle`

### Step 6: Test Upload

The script will show your channel info if successful!

---

## 🚀 Usage Examples

### Generate and Post to Instagram

```bash
python automation/auto_reel_generator.py --auto-post --platform instagram
```

### Generate and Post to YouTube

```bash
python automation/auto_reel_generator.py --auto-post --platform youtube
```

### Generate and Post to Both

```bash
python automation/auto_reel_generator.py --auto-post --platform instagram youtube
```

### Batch Generate 10 Reels and Post

```bash
python automation/auto_reel_generator.py --count 10 --auto-post --platform youtube
```

### Generate with Specific Theme

```bash
python automation/auto_reel_generator.py --theme "Space adventure" --auto-post --platform instagram youtube
```

---

## 📋 Requirements

Add these to `requirements.txt`:

```txt
# Social Media APIs
google-auth-oauthlib>=1.0.0
google-auth-httplib2>=0.1.0
google-api-python-client>=2.0.0
requests>=2.31.0
```

Install:
```bash
pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client requests
```

---

## 🔒 Security Best Practices

### 1. Never Commit Secrets

Add to `.gitignore`:
```
client_secrets.json
youtube_token.pickle
.env
```

### 2. Use Environment Variables

Store tokens in `.env`:
```env
INSTAGRAM_ACCESS_TOKEN=your_token
INSTAGRAM_ACCOUNT_ID=your_id
```

### 3. Rotate Tokens Regularly

- Instagram: Generate new access token monthly
- YouTube: Refresh token expires after 6 months of inactivity

---

## 🐛 Troubleshooting

### Instagram: "Invalid Access Token"

**Solution:**
1. Generate new token in Graph API Explorer
2. Ensure all required permissions are granted
3. Check token hasn't expired

### Instagram: "Video URL not accessible"

**Solution:**
- Video must be publicly accessible via HTTPS
- Use ngrok or deploy to server for testing
- Or upload video to cloud storage (S3, Cloudinary)

### YouTube: "Quota Exceeded"

**Solution:**
- YouTube API has daily quota limits
- Default: 10,000 units/day
- Each upload costs ~1,600 units
- Request quota increase in Google Cloud Console

### YouTube: "OAuth Error"

**Solution:**
1. Delete `youtube_token.pickle`
2. Run authentication again
3. Ensure correct scopes in `client_secrets.json`

---

## 📊 API Limits

### Instagram Graph API
- **Rate Limit:** 200 calls/hour per user
- **Video Size:** Max 100MB
- **Video Length:** 3 seconds - 60 minutes
- **Aspect Ratio:** 9:16 (vertical) recommended for Reels

### YouTube Data API v3
- **Quota:** 10,000 units/day (default)
- **Upload Cost:** ~1,600 units per video
- **Daily Uploads:** ~6 videos/day (with default quota)
- **Video Size:** Max 256GB (128GB recommended)
- **Video Length:** Max 15 minutes (verify account for longer)

---

## 🎯 Best Practices

### For Instagram Reels
1. ✅ Use 9:16 aspect ratio (vertical)
2. ✅ Add #Shorts or #Reels hashtags
3. ✅ Keep under 60 seconds
4. ✅ Add captions (max 2,200 characters)
5. ✅ Use trending audio (if possible)

### For YouTube Shorts
1. ✅ Use 9:16 aspect ratio (vertical)
2. ✅ Add #Shorts in title or description
3. ✅ Keep under 60 seconds
4. ✅ Engaging thumbnail (auto-generated is fine)
5. ✅ Use relevant tags

---

## 📈 Monitoring

### Check Instagram Posts
```python
from automation.social_media.instagram_poster import InstagramPoster

poster = InstagramPoster()
info = poster.get_account_info()
print(f"Total posts: {info['media_count']}")
```

### Check YouTube Uploads
```python
from automation.social_media.youtube_poster import YouTubePoster

poster = YouTubePoster()
videos = poster.list_my_videos(max_results=10)
for video in videos:
    print(f"{video['title']}: {video['url']}")
```

---

## 🌟 Advanced Features

### Schedule Posts
Use cron (Linux/Mac) or Task Scheduler (Windows):

```bash
# Generate and post every 6 hours
0 */6 * * * cd /path/to/project && python automation/auto_reel_generator.py --auto-post --platform youtube
```

### Custom Captions
Modify `auto_reel_generator.py`:

```python
caption = f"""
🎬 {story.title}

{story.theme}

🤖 100% AI Generated
🎨 No human editing required

#AI #AIArt #Shorts #Reels #Technology
"""
```

### Analytics Integration
Track performance with:
- Instagram Insights API
- YouTube Analytics API

---

## ✅ Setup Checklist

- [ ] Facebook App created
- [ ] Instagram Graph API added
- [ ] Instagram Business Account linked
- [ ] Instagram access token obtained
- [ ] Instagram account ID obtained
- [ ] Google Cloud Project created
- [ ] YouTube Data API v3 enabled
- [ ] OAuth credentials downloaded
- [ ] YouTube authentication completed
- [ ] Dependencies installed
- [ ] Environment variables set
- [ ] Test posts successful

---

## 📚 Additional Resources

- [Instagram Graph API Docs](https://developers.facebook.com/docs/instagram-api)
- [YouTube Data API Docs](https://developers.google.com/youtube/v3)
- [Instagram Content Publishing](https://developers.facebook.com/docs/instagram-api/guides/content-publishing)
- [YouTube Upload Guide](https://developers.google.com/youtube/v3/guides/uploading_a_video)

---

## 🎓 For Assignment Submission

When demonstrating for the assignment:

1. **Show Setup** - Explain API configuration
2. **Demo Command** - Run auto-generation with posting
3. **Show Results** - Display posted content on platforms
4. **Explain Code** - Walk through integration logic
5. **Discuss Scalability** - How to handle rate limits

**This implementation shows professional-grade social media integration!** 🚀
