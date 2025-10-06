"""
Test story generation
Run: python test_story.py
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ai_Reel_Project.settings')
django.setup()

from generator.services import StoryGeneratorService

print("="*60)
print("TESTING STORY GENERATION")
print("="*60)

theme = "Space adventure with astronauts"
print(f"\nTheme: {theme}")

service = StoryGeneratorService()
title, content, scenes = service.generate_story(theme)

print(f"\nTitle: {title}")
print(f"Content: {content[:100]}...")
print(f"\nScenes: {len(scenes)}")

for scene in scenes:
    print(f"\nScene {scene['scene_number']}:")
    print(f"  Description: {scene['description'][:60]}...")
    print(f"  Visual: {scene['visual_prompt'][:60]}...")

print("\n" + "="*60)
if len(scenes) > 0:
    print("✓ STORY GENERATION WORKS!")
else:
    print("✗ NO SCENES GENERATED!")
print("="*60)
