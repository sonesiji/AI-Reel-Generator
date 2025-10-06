"""
Complete system diagnostic
Run: python diagnose.py
"""

import os
import sys
from dotenv import load_dotenv

load_dotenv()

print("="*60)
print("SYSTEM DIAGNOSTIC")
print("="*60)

# 1. Check token
token = os.getenv('REPLICATE_API_TOKEN', '')
print(f"\n1. Replicate Token:")
if token:
    print(f"   [OK] Found: {token[:15]}...")
else:
    print(f"   [ERROR] Not found in .env")

# 2. Check replicate module
print(f"\n2. Replicate Module:")
try:
    import replicate
    print(f"   [OK] Installed")
except:
    print(f"   [ERROR] Not installed - run: pip install replicate")

# 3. Check Django setup
print(f"\n3. Django Setup:")
try:
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ai_Reel_Project.settings')
    import django
    django.setup()
    print(f"   [OK] Django configured")
except Exception as e:
    print(f"   [ERROR] {e}")

# 4. Check services
print(f"\n4. Services:")
try:
    from generator.services import AIVideoGeneratorService
    service = AIVideoGeneratorService()
    can_gen = service.can_generate_videos()
    print(f"   [OK] AIVideoGeneratorService imported")
    print(f"   Can generate videos: {can_gen}")
except Exception as e:
    print(f"   [ERROR] {e}")

# 5. Check story generator
print(f"\n5. Story Generator:")
try:
    from generator.services import StoryGeneratorService
    sg = StoryGeneratorService()
    title, content, scenes = sg.generate_story("test")
    print(f"   [OK] Story generator works")
    print(f"   Scenes generated: {len(scenes)}")
except Exception as e:
    print(f"   [ERROR] {e}")

print("\n" + "="*60)
print("SUMMARY")
print("="*60)

if token and can_gen and len(scenes) > 0:
    print("\n[OK] Everything looks good!")
    print("\nNext steps:")
    print("1. python manage.py runserver")
    print("2. Go to http://127.0.0.1:8000/")
    print("3. Create a reel")
    print("4. WATCH THE CONSOLE for [AI VIDEO] messages")
else:
    print("\n[ERROR] Some issues found. Check above.")

print("="*60)
