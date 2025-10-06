# 🚀 Quick Start Guide

Get your AI Story & Reel Creator up and running in 5 minutes!

## Prerequisites

- Python 3.8+ installed
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))
- FFmpeg installed (for video processing)

## Installation Steps

### Option 1: Automated Setup (Recommended)

1. **Open Terminal/Command Prompt** in the project directory

2. **Run the setup script:**
   ```bash
   python setup.py
   ```

3. **Add your OpenAI API key** to `.env` file:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

4. **Start the server:**
   ```bash
   python manage.py runserver
   ```

5. **Open your browser** and go to: http://127.0.0.1:8000/

### Option 2: Manual Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create .env file:**
   ```bash
   copy .env.example .env
   ```
   Then edit `.env` and add your OpenAI API key

3. **Create directories:**
   ```bash
   mkdir media\images media\videos static
   ```

4. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start server:**
   ```bash
   python manage.py runserver
   ```

6. **Open browser:** http://127.0.0.1:8000/

## First Reel

1. Enter a theme (e.g., "A magical forest adventure")
2. Click "Create My Reel"
3. Wait 3-5 minutes while AI creates your reel
4. Watch, download, or share!

## Troubleshooting

**"No module named 'openai'"**
- Run: `pip install -r requirements.txt`

**"Invalid API key"**
- Check your `.env` file has the correct OpenAI API key
- Verify the key at https://platform.openai.com/api-keys

**"FFmpeg not found"**
- Install FFmpeg:
  - Windows: https://ffmpeg.org/download.html
  - Mac: `brew install ffmpeg`
  - Linux: `sudo apt-get install ffmpeg`

**Video compilation fails**
- Ensure FFmpeg is in your system PATH
- Check that images were generated successfully
- Look for error messages in the console

## Need Help?

Check the full [README.md](README.md) for detailed documentation.

---

**Enjoy creating amazing reels! 🎬✨**
