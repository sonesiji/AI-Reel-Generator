# 🎥 AI Story & Reel Creator

A powerful AI-driven system that automatically creates short, engaging video reels based on any theme. Transform a simple idea into a complete mini-story with characters, settings, scenes, and visuals, then compile it into a professional video reel ready to share on social media.

## 🌟 Features

- **AI Story Generation**: Automatically creates creative stories based on your theme using GPT-4
- **Visual Generation**: Generates stunning images for each scene using DALL-E 3
- **Video Compilation**: Compiles scenes into a professional video reel with transitions and text overlays
- **Modern UI**: Beautiful, responsive interface built with TailwindCSS
- **Real-time Progress**: Live updates as your reel is being created
- **Download & Share**: Download your completed reels or share them directly

## 🚀 How It Works

1. **Theme Selection**: Enter any theme (e.g., "A Magical Forest Adventure", "Love Beyond Time")
2. **Story Creation**: AI generates a creative story broken into 5-7 scenes
3. **Visual Generation**: AI creates matching visuals for each scene
4. **Scene Creation**: Pairs text with visuals and adds captions
5. **Reel Compilation**: Assembles everything into a smooth video with transitions
6. **Preview & Download**: Watch, download, or share your completed reel

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API Key (for GPT-4 and DALL-E 3)
- FFmpeg (for video processing)

## 🛠️ Installation

### 1. Clone or Navigate to the Project

```bash
cd c:\Users\sones\Desktop\Ai_Reel_Project
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install FFmpeg

**Windows:**
- Download FFmpeg from https://ffmpeg.org/download.html
- Extract and add to PATH

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

### 6. Set Up Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

**Get your OpenAI API key:**
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy and paste it into your `.env` file

### 7. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 9. Create Required Directories

```bash
mkdir media
mkdir media\images
mkdir media\videos
mkdir static
```

### 10. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## 📁 Project Structure

```
Ai_Reel_Project/
├── Ai_Reel_Project/          # Django project settings
│   ├── settings.py           # Main settings
│   ├── urls.py              # URL routing
│   └── wsgi.py              # WSGI config
├── generator/                # Main application
│   ├── models.py            # Database models (Story, Scene, Reel)
│   ├── views.py             # Views and API endpoints
│   ├── admin.py             # Admin interface
│   ├── urls.py              # App URL routing
│   └── services/            # Business logic
│       ├── story_generator.py    # AI story generation
│       ├── image_generator.py    # AI image generation
│       └── video_compiler.py     # Video compilation
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── index.html          # Main page
│   ├── view_reel.html      # Reel viewer
│   └── error.html          # Error page
├── media/                   # Generated content
│   ├── images/             # Generated images
│   └── videos/             # Compiled videos
├── static/                  # Static files
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
└── README.md               # This file
```

## 🎨 Usage

### Creating a Reel

1. Open http://127.0.0.1:8000/ in your browser
2. Enter a theme in the input field (e.g., "A Journey Through Space")
3. Click "Create My Reel"
4. Watch the progress as your reel is created:
   - Story generation
   - Visual generation
   - Video compilation
5. Once complete, watch, download, or share your reel

### API Endpoints

- `POST /api/create-reel/` - Create a new reel
  ```json
  {
    "theme": "Your theme here"
  }
  ```

- `GET /api/story/<id>/status/` - Get story/reel status
- `GET /api/reels/` - List all completed reels
- `GET /reel/<id>/` - View specific reel

### Admin Interface

Access the admin panel at http://127.0.0.1:8000/admin/

- View all stories, scenes, and reels
- Monitor creation status
- Manage content

## ⚙️ Configuration

### OpenAI Settings

The system uses:
- **GPT-4** for story generation
- **DALL-E 3** for image generation (1792x1024 resolution)

### Video Settings

Default settings in `video_compiler.py`:
- **Resolution**: 1920x1080 (HD)
- **FPS**: 24
- **Codec**: H.264
- **Scene Duration**: 3 seconds (configurable)

### Customization

You can customize:
- Scene duration in `models.py` (Scene model)
- Video resolution in `video_compiler.py`
- Story length in `story_generator.py`
- Image style/quality in `image_generator.py`

## 🔧 Troubleshooting

### Common Issues

**1. OpenAI API Error**
- Verify your API key is correct in `.env`
- Check your OpenAI account has credits
- Ensure you have access to GPT-4 and DALL-E 3

**2. Video Compilation Fails**
- Ensure FFmpeg is installed and in PATH
- Check that images were generated successfully
- Verify sufficient disk space

**3. Images Not Displaying**
- Check MEDIA_ROOT and MEDIA_URL in settings.py
- Ensure media directories exist
- Verify file permissions

**4. Import Errors**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Activate virtual environment

### Debug Mode

To see detailed error messages, ensure `DEBUG = True` in `settings.py` (default for development).

## 💡 Tips for Best Results

1. **Theme Ideas**: Be specific and creative
   - Good: "A rainy evening in Paris with two strangers meeting at a café"
   - Basic: "Paris"

2. **API Costs**: Each reel uses:
   - 1 GPT-4 API call for story
   - 5-7 DALL-E 3 API calls for images
   - Estimated cost: $0.50-$1.00 per reel

3. **Processing Time**: 
   - Story generation: 10-30 seconds
   - Image generation: 30-60 seconds per image
   - Video compilation: 20-40 seconds
   - Total: 3-5 minutes per reel

## 🚀 Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure a production database (PostgreSQL recommended)
3. Set up a proper web server (Gunicorn + Nginx)
4. Use a task queue (Celery) for background processing
5. Set up cloud storage for media files (AWS S3, etc.)
6. Configure proper environment variables
7. Enable HTTPS

## 📝 License

This project is for educational and personal use.

## 🤝 Contributing

Feel free to fork, modify, and enhance this project!

## 📧 Support

For issues or questions:
- Check the troubleshooting section
- Review OpenAI API documentation
- Check Django documentation

## 🎉 Acknowledgments

- **OpenAI** for GPT-4 and DALL-E 3
- **Django** for the web framework
- **MoviePy** for video processing
- **TailwindCSS** for the beautiful UI

---

**Happy Creating! 🎬✨**
