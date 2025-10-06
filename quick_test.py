import os
import requests
from dotenv import load_dotenv

load_dotenv()

print("="*60)
print("API TEST")
print("="*60)

# Check HF key
hf_key = os.getenv('HUGGINGFACE_API_KEY', '')
if hf_key:
    print(f"\n[OK] HF Key: {hf_key[:15]}...")
    
    # Test image API
    print("\nTesting Stable Diffusion...")
    try:
        url = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"
        headers = {"Authorization": f"Bearer {hf_key}"}
        r = requests.post(url, headers=headers, json={"inputs": "sunset"}, timeout=60)
        print(f"Status: {r.status_code}")
        if r.status_code == 200:
            print("[OK] Image API works!")
        elif r.status_code == 503:
            print("[WAIT] Model loading, try again in 20 seconds")
        else:
            print(f"[ERROR] {r.text[:200]}")
    except Exception as e:
        print(f"[ERROR] {e}")
else:
    print("\n[NO KEY] Add HUGGINGFACE_API_KEY to .env")
    print("Get free at: https://huggingface.co/settings/tokens")

# Test Unsplash
print("\nTesting Unsplash...")
try:
    r = requests.get("https://source.unsplash.com/800x600/?nature", timeout=10)
    if r.status_code == 200:
        print("[OK] Unsplash works!")
except Exception as e:
    print(f"[ERROR] {e}")

print("\n" + "="*60)
print("Run: python manage.py runserver")
print("="*60)
