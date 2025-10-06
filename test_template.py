import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ai_Reel_Project.settings')
django.setup()

from generator.services import StoryGeneratorService

service = StoryGeneratorService()
theme = "Space adventure"

# Get template output
template_output = service._generate_with_template(theme)

print("TEMPLATE OUTPUT:")
print("="*60)
print(template_output)
print("="*60)

# Try to parse it
title, content, scenes = service._parse_story_response(template_output, theme)

print(f"\nParsed:")
print(f"Title: {title}")
print(f"Scenes: {len(scenes)}")
for s in scenes:
    print(f"  Scene {s['scene_number']}: {s['description'][:40]}...")
