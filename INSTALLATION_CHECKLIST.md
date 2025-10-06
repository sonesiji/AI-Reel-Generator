# ✅ Installation Checklist

Use this checklist to ensure your AI Story & Reel Creator is properly set up.

## Pre-Installation

- [ ] Python 3.8 or higher installed
- [ ] pip package manager available
- [ ] OpenAI account created
- [ ] OpenAI API key obtained from https://platform.openai.com/api-keys
- [ ] FFmpeg downloaded and ready to install

## Installation Steps

### 1. Environment Setup
- [ ] Navigated to project directory
- [ ] Created virtual environment: `python -m venv venv`
- [ ] Activated virtual environment:
  - Windows: `venv\Scripts\activate`
  - Mac/Linux: `source venv/bin/activate`

### 2. Dependencies
- [ ] Installed Python packages: `pip install -r requirements.txt`
- [ ] Verified installation: `pip list`
- [ ] FFmpeg installed and added to PATH
- [ ] Verified FFmpeg: `ffmpeg -version`

### 3. Configuration
- [ ] Created `.env` file from `.env.example`
- [ ] Added OpenAI API key to `.env` file
- [ ] Verified `.env` file is not in git (check `.gitignore`)

### 4. Database Setup
- [ ] Created migrations: `python manage.py makemigrations`
- [ ] Applied migrations: `python manage.py migrate`
- [ ] Verified database file created: `db.sqlite3`

### 5. Directory Structure
- [ ] Created `media` directory
- [ ] Created `media/images` subdirectory
- [ ] Created `media/videos` subdirectory
- [ ] Created `static` directory

### 6. Optional: Admin Setup
- [ ] Created superuser: `python manage.py createsuperuser`
- [ ] Noted admin credentials

## Testing

### 7. Server Start
- [ ] Started development server: `python manage.py runserver`
- [ ] No errors in console
- [ ] Server running on http://127.0.0.1:8000/

### 8. Frontend Access
- [ ] Opened http://127.0.0.1:8000/ in browser
- [ ] Homepage loads correctly
- [ ] No console errors in browser
- [ ] Form is visible and functional

### 9. Admin Access (Optional)
- [ ] Accessed http://127.0.0.1:8000/admin/
- [ ] Logged in with superuser credentials
- [ ] Can see Story, Scene, and Reel models

### 10. API Testing
- [ ] Can access http://127.0.0.1:8000/api/reels/
- [ ] Returns JSON response (empty array initially)

## First Reel Creation

### 11. Create Test Reel
- [ ] Entered a simple theme (e.g., "A sunset at the beach")
- [ ] Clicked "Create My Reel"
- [ ] Status section appears
- [ ] Step 1 (Story Generation) starts
- [ ] Story appears in preview
- [ ] Step 2 (Image Generation) starts
- [ ] Images appear in gallery
- [ ] Step 3 (Video Compilation) starts
- [ ] Video player appears
- [ ] Video plays successfully
- [ ] Can download video

### 12. Verify Generated Files
- [ ] Images saved in `media/images/`
- [ ] Video saved in `media/videos/`
- [ ] Thumbnail created (if applicable)
- [ ] Database entries created (check admin panel)

## Troubleshooting

### Common Issues Checklist

**If server won't start:**
- [ ] Virtual environment activated
- [ ] All dependencies installed
- [ ] No port conflicts (8000 is available)
- [ ] Migrations applied

**If API key error:**
- [ ] `.env` file exists in project root
- [ ] API key is correct (no extra spaces)
- [ ] API key has proper format: `sk-...`
- [ ] OpenAI account has credits

**If images don't generate:**
- [ ] OpenAI API key is valid
- [ ] Account has access to DALL-E 3
- [ ] Internet connection is stable
- [ ] `media/images/` directory exists and is writable

**If video compilation fails:**
- [ ] FFmpeg is installed
- [ ] FFmpeg is in system PATH
- [ ] Images were generated successfully
- [ ] `media/videos/` directory exists and is writable
- [ ] Sufficient disk space available

**If frontend doesn't load:**
- [ ] Server is running
- [ ] Correct URL: http://127.0.0.1:8000/
- [ ] No browser console errors
- [ ] Templates directory exists

## Performance Verification

### 13. System Performance
- [ ] Story generation completes in < 30 seconds
- [ ] Each image generates in < 15 seconds
- [ ] Video compilation completes in < 60 seconds
- [ ] Total time < 5 minutes
- [ ] No memory errors
- [ ] No timeout errors

## Security Checklist

### 14. Security Verification
- [ ] `.env` file is in `.gitignore`
- [ ] API key not visible in code
- [ ] `DEBUG = True` only in development
- [ ] Secret key is secure
- [ ] No sensitive data in version control

## Documentation Review

### 15. Documentation
- [ ] Read README.md
- [ ] Reviewed QUICKSTART.md
- [ ] Checked PROJECT_OVERVIEW.md
- [ ] Understand the workflow
- [ ] Know where to find help

## Production Readiness (Optional)

### 16. Production Preparation
- [ ] Set `DEBUG = False` in settings.py
- [ ] Configured `ALLOWED_HOSTS`
- [ ] Set up PostgreSQL database
- [ ] Configured static files serving
- [ ] Set up media files storage (S3, etc.)
- [ ] Implemented Celery for background tasks
- [ ] Set up monitoring and logging
- [ ] Configured HTTPS
- [ ] Implemented rate limiting
- [ ] Set up backups

## Final Verification

### 17. Complete System Test
- [ ] Created 3 different themed reels
- [ ] All reels completed successfully
- [ ] Videos play correctly
- [ ] Downloads work
- [ ] Admin panel shows all data
- [ ] No errors in console
- [ ] System is stable

---

## ✅ Installation Complete!

If all items are checked, your AI Story & Reel Creator is ready to use!

**Next Steps:**
1. Start creating amazing reels
2. Experiment with different themes
3. Share your creations
4. Explore customization options

**Need Help?**
- Check README.md for detailed documentation
- Review troubleshooting section
- Check console logs for errors
- Verify all prerequisites are met

---

**Happy Creating! 🎬✨**

*Installation Date: _______________*
*Installed By: _______________*
*Notes: _______________*
