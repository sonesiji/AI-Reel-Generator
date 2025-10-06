"""
Test Replicate API setup
Run: python test_replicate.py
"""

import os
from dotenv import load_dotenv

# Load .env
load_dotenv()

print("="*60)
print("REPLICATE API TEST")
print("="*60)

# Check token
token = os.getenv('REPLICATE_API_TOKEN', '')

if token:
    print(f"\n[OK] Token found: {token[:15]}...")
    print(f"[OK] Token length: {len(token)} characters")
    
    # Test import
    try:
        import replicate
        print("[OK] Replicate module imported")
        
        # Set token
        os.environ["REPLICATE_API_TOKEN"] = token
        print("[OK] Token set in environment")
        
        print("\n" + "="*60)
        print("READY TO GENERATE AI VIDEOS!")
        print("="*60)
        print("\nRun: python manage.py runserver")
        print("Then create a reel at: http://127.0.0.1:8000/")
        
    except ImportError:
        print("[ERROR] Replicate not installed")
        print("Run: pip install replicate")
else:
    print("\n[ERROR] No REPLICATE_API_TOKEN in .env")
    print("\nAdd this line to your .env file:")
    print("REPLICATE_API_TOKEN=r8_YBnLTu0YJGyAKVav0TC1GABefvsDkuV1PKg61")

print("="*60)
