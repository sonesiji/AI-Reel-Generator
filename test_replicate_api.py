"""
Test Replicate API Token Validity
This script will actually test if your token works with Replicate
"""

import os
from dotenv import load_dotenv
import replicate

# Load environment
load_dotenv()

print("\n" + "="*60)
print("REPLICATE API VALIDATION TEST")
print("="*60)

# Get token
token = os.getenv('REPLICATE_API_TOKEN')

if not token:
    print("\n✗ ERROR: No token found in .env file")
    print("Add: REPLICATE_API_TOKEN=your_token_here")
    exit(1)

print(f"\n[1/4] Token found: {token[:20]}...")
print(f"[2/4] Token length: {len(token)} characters")

# Set token
os.environ['REPLICATE_API_TOKEN'] = token

# Test 1: Try to list models (doesn't cost anything)
print("\n[3/4] Testing API connection...")
try:
    client = replicate.Client(api_token=token)
    print("✓ Client created successfully")
except Exception as e:
    print(f"✗ Failed to create client: {e}")
    exit(1)

# Test 2: Try to get a model (doesn't cost anything)
print("\n[4/4] Testing authentication...")
try:
    # This just checks if we can access the API, doesn't run anything
    model = replicate.models.get("bytedance/seedance-1-pro")
    print("✓ Authentication successful!")
    print(f"✓ Can access model: {model.name}")
    print(f"✓ Model owner: {model.owner}")
    
    print("\n" + "="*60)
    print("✅ YOUR TOKEN IS VALID AND WORKING!")
    print("="*60)
    print("\nYou can now generate AI videos!")
    print("Run: python manage.py runserver")
    print("Then go to: http://127.0.0.1:8000/")
    print("="*60)
    
except replicate.exceptions.ReplicateError as e:
    print(f"\n✗ Authentication failed!")
    print(f"Error: {e}")
    
    if "401" in str(e) or "Unauthenticated" in str(e):
        print("\n" + "="*60)
        print("❌ TOKEN IS INVALID OR EXPIRED")
        print("="*60)
        print("\nPossible reasons:")
        print("1. Token has expired")
        print("2. Token was revoked")
        print("3. Token is incorrect")
        print("\nSolution:")
        print("1. Go to: https://replicate.com/account/api-tokens")
        print("2. Create a new token")
        print("3. Update .env file with new token")
        print("4. Run this test again")
        print("="*60)
    elif "402" in str(e) or "payment" in str(e).lower():
        print("\n" + "="*60)
        print("💰 NO CREDITS AVAILABLE")
        print("="*60)
        print("\nYour token is valid but you have no credits.")
        print("Add credits at: https://replicate.com/account/billing")
        print("="*60)
    else:
        print(f"\nUnexpected error: {e}")
    
    exit(1)

except Exception as e:
    print(f"\n✗ Unexpected error: {e}")
    exit(1)
