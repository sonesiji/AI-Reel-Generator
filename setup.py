"""
Setup script for AI Story & Reel Creator
Run this script to set up the project automatically
"""

import os
import sys
import subprocess
from pathlib import Path

def print_step(step_num, message):
    """Print a formatted step message"""
    print(f"\n{'='*60}")
    print(f"STEP {step_num}: {message}")
    print('='*60)

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n→ {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {e}")
        print(f"Output: {e.output}")
        return False

def create_directories():
    """Create required directories"""
    dirs = [
        'media',
        'media/images',
        'media/videos',
        'static',
    ]
    
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directory: {dir_path}")

def check_env_file():
    """Check if .env file exists"""
    if not Path('.env').exists():
        print("\n⚠ WARNING: .env file not found!")
        print("Creating .env from .env.example...")
        
        if Path('.env.example').exists():
            import shutil
            shutil.copy('.env.example', '.env')
            print("✓ Created .env file")
            print("\n⚠ IMPORTANT: Edit .env and add your OpenAI API key!")
            print("   Get your key from: https://platform.openai.com/api-keys")
        else:
            print("✗ .env.example not found!")
    else:
        print("✓ .env file exists")

def main():
    """Main setup function"""
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║                                                        ║
    ║        AI STORY & REEL CREATOR - SETUP SCRIPT         ║
    ║                                                        ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    # Step 1: Check Python version
    print_step(1, "Checking Python Version")
    python_version = sys.version_info
    print(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("✗ Python 3.8 or higher is required!")
        sys.exit(1)
    print("✓ Python version is compatible")
    
    # Step 2: Install dependencies
    print_step(2, "Installing Python Dependencies")
    if not run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing packages from requirements.txt"
    ):
        print("✗ Failed to install dependencies")
        sys.exit(1)
    
    # Step 3: Create directories
    print_step(3, "Creating Required Directories")
    create_directories()
    
    # Step 4: Check environment file
    print_step(4, "Checking Environment Configuration")
    check_env_file()
    
    # Step 5: Run migrations
    print_step(5, "Setting Up Database")
    if not run_command(
        f"{sys.executable} manage.py makemigrations",
        "Creating migrations"
    ):
        print("⚠ Warning: Failed to create migrations")
    
    if not run_command(
        f"{sys.executable} manage.py migrate",
        "Running migrations"
    ):
        print("✗ Failed to run migrations")
        sys.exit(1)
    
    # Step 6: Check FFmpeg
    print_step(6, "Checking FFmpeg Installation")
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        print("✓ FFmpeg is installed")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠ WARNING: FFmpeg not found!")
        print("  Video compilation will not work without FFmpeg.")
        print("  Please install FFmpeg:")
        print("  - Windows: Download from https://ffmpeg.org/download.html")
        print("  - Mac: brew install ffmpeg")
        print("  - Linux: sudo apt-get install ffmpeg")
    
    # Final message
    print(f"\n{'='*60}")
    print("✓ SETUP COMPLETE!")
    print('='*60)
    print("\nNext steps:")
    print("1. Edit .env and add your OpenAI API key")
    print("2. (Optional) Create a superuser: python manage.py createsuperuser")
    print("3. Run the server: python manage.py runserver")
    print("4. Open http://127.0.0.1:8000/ in your browser")
    print("\nHappy creating! 🎬✨\n")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✗ Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n✗ Unexpected error: {e}")
        sys.exit(1)
