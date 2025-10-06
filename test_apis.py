"""
Test script to verify your APIs are working
Run: python test_apis.py
"""

import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 60)
print("TESTING YOUR API SETUP")
print("=" * 60)

# Test 1: Check Hugging Face API
print("\n[1] Testing Hugging Face API...")
hf_key = os.getenv('HUGGINGFACE_API_KEY', '')

if hf_key:
    print(f"✓ Hugging Face key found: {hf_key[:10]}...")
    
    # Test story generation
    print("   Testing story generation...")
    try:
        API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"
        headers = {"Authorization": f"Bearer {hf_key}"}
        response = requests.post(
            API_URL,
            headers=headers,
            json={"inputs": "Write a short story about space"},
            timeout=30
        )
        
        if response.status_code == 200:
            print("   ✓ Story generation API works!")
        elif response.status_code == 503:
            print("   ⚠ Model is loading (this is normal, wait 20 seconds)")
        else:
            print(f"   ✗ Error: {response.status_code} - {response.text[:100]}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Test image generation
    print("   Testing image generation...")
    try:
        API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"
        headers = {"Authorization": f"Bearer {hf_key}"}
        response = requests.post(
            API_URL,
            headers=headers,
            json={"inputs": "a beautiful sunset"},
            timeout=60
        )
        
        if response.status_code == 200:
            print("   ✓ Image generation API works!")
        elif response.status_code == 503:
            print("   ⚠ Model is loading (this is normal, wait 20 seconds)")
        else:
            print(f"   ✗ Error: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
else:
    print("✗ No Hugging Face key found")
    print("  Get one free at: https://huggingface.co/settings/tokens")

# Test 2: Check Unsplash
print("\n[2] Testing Unsplash (free, no key needed)...")
try:
    url = "https://source.unsplash.com/800x600/?nature"
    response = requests.get(url, timeout=10, allow_redirects=True)
    if response.status_code == 200 and len(response.content) > 1000:
        print("✓ Unsplash works! (fallback image source)")
    else:
        print(f"✗ Unsplash error: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 3: Check Lorem Picsum
print("\n[3] Testing Lorem Picsum (free, no key needed)...")
try:
    url = "https://picsum.photos/800/600"
    response = requests.get(url, timeout=10, allow_redirects=True)
    if response.status_code == 200:
        print("✓ Lorem Picsum works! (backup image source)")
    else:
        print(f"✗ Lorem Picsum error: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 4: Check dependencies
print("\n[4] Checking Python dependencies...")
try:
    import PIL
    print("✓ Pillow installed")
except:
    print("✗ Pillow not installed - run: pip install Pillow")

try:
    import moviepy
    print("✓ MoviePy installed")
except:
    print("✗ MoviePy not installed - run: pip install moviepy")

try:
    import django
    print("✓ Django installed")
except:
    print("✗ Django not installed - run: pip install Django")

# Summary
print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)

if hf_key:
    print("[OK] You have Hugging Face API - will use AI generation")
    print("   Stories: AI-generated")
    print("   Images: AI-generated (Stable Diffusion)")
else:
    print("[WARNING] No Hugging Face API - using free alternatives")
    print("   Stories: Template-based")
    print("   Images: Unsplash stock photos")
    print("\n   [TIP] Get better quality with free Hugging Face:")
    print("   1. Sign up: https://huggingface.co/join")
    print("   2. Get token: https://huggingface.co/settings/tokens")
    print("   3. Add to .env: HUGGINGFACE_API_KEY=hf_...")

print("\n[OK] System ready to create reels!")
print("   Run: python manage.py runserver")
print("   Then go to: http://127.0.0.1:8000/")
print("=" * 60)
