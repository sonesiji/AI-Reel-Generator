"""
Test AI video generation with Replicate
Run: python test_ai_video.py
"""

import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ai_Reel_Project.settings')
django.setup()

from generator.services import AIVideoGeneratorService

print("="*60)
print("TESTING AI VIDEO GENERATION")
print("="*60)

service = AIVideoGeneratorService()

print(f"\nCan generate videos: {service.can_generate_videos()}")
print(f"API token present: {bool(service.api_token)}")

if service.can_generate_videos():
    print("\n[OK] System is ready to generate AI videos!")
    print("\nTest prompt: 'Astronaut floating in space'")
    print("\nGenerating 5-second test video...")
    print("(This will take 30-60 seconds...)\n")
    
    try:
        # Generate a short 5-second test video
        video_path = service.generate_full_story_video(
            story_prompt="Astronaut floating in space with Earth in background, stars twinkling, peaceful atmosphere",
            story_id=999,
            duration=5  # Just 5 seconds for testing
        )
        
        if video_path:
            print(f"\n{'='*60}")
            print(f"SUCCESS! AI Video generated!")
            print(f"Path: {video_path}")
            print(f"{'='*60}")
        else:
            print("\nFailed to generate video")
            
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
else:
    print("\n[ERROR] Cannot generate videos!")
    print("Check:")
    print("1. REPLICATE_API_TOKEN in .env file")
    print("2. replicate module installed: pip install replicate")

print("\n" + "="*60)
