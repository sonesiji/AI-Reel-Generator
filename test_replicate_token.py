"""
Test Replicate API Token - Comprehensive Check
"""
import os
from dotenv import load_dotenv

# Load .env file
print("="*60)
print("REPLICATE API TOKEN DIAGNOSTIC")
print("="*60)

# Step 1: Check if .env file exists
env_path = os.path.join(os.path.dirname(__file__), '.env')
print(f"\n[1] Checking .env file...")
print(f"    Path: {env_path}")
print(f"    Exists: {os.path.exists(env_path)}")

if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        content = f.read()
        print(f"    Content preview: {content[:100]}")

# Step 2: Load environment variables
print(f"\n[2] Loading environment variables...")
load_dotenv()
print(f"    ✓ dotenv loaded")

# Step 3: Get token from environment
token = os.getenv('REPLICATE_API_TOKEN', '')
print(f"\n[3] Token from environment:")
print(f"    Found: {bool(token)}")
if token:
    print(f"    Length: {len(token)} characters")
    print(f"    Preview: {token[:20]}...")
    print(f"    Starts with 'r8_': {token.startswith('r8_')}")
else:
    print(f"    ✗ NO TOKEN FOUND")

# Step 4: Test with Replicate library
print(f"\n[4] Testing Replicate library...")
try:
    import replicate
    print(f"    ✓ Replicate module imported")
    
    if token:
        # Set token
        os.environ['REPLICATE_API_TOKEN'] = token
        
        # Try to create a client
        try:
            client = replicate.Client(api_token=token)
            print(f"    ✓ Client created")
            
            # Try a simple API call (list models - doesn't cost anything)
            print(f"\n[5] Testing API connection...")
            try:
                # This is a read-only operation
                models = client.models.list()
                print(f"    ✓ API CONNECTION SUCCESSFUL!")
                print(f"    Token is VALID and working")
            except Exception as e:
                print(f"    ✗ API call failed: {e}")
                print(f"\n    DIAGNOSIS:")
                if "401" in str(e) or "Unauthenticated" in str(e):
                    print(f"    - Token is INVALID or EXPIRED")
                    print(f"    - Get a new token from: https://replicate.com/account/api-tokens")
                elif "403" in str(e):
                    print(f"    - Token doesn't have required permissions")
                else:
                    print(f"    - Network or API issue: {e}")
        except Exception as e:
            print(f"    ✗ Client creation failed: {e}")
    else:
        print(f"    ✗ Cannot test - no token found")
        
except ImportError:
    print(f"    ✗ Replicate module not installed")
    print(f"    Run: pip install replicate")

# Step 6: Django settings check
print(f"\n[6] Testing Django settings...")
try:
    import django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ai_Reel_Project.settings')
    django.setup()
    
    from django.conf import settings
    django_token = settings.REPLICATE_API_TOKEN
    
    print(f"    ✓ Django settings loaded")
    print(f"    Token in settings: {bool(django_token)}")
    if django_token:
        print(f"    Length: {len(django_token)} characters")
        print(f"    Preview: {django_token[:20]}...")
        print(f"    Matches .env: {django_token == token}")
    
except Exception as e:
    print(f"    ✗ Django error: {e}")

print("\n" + "="*60)
print("SUMMARY")
print("="*60)

if token:
    print(f"✓ Token found in .env file")
    print(f"⚠ Token validation: Run test above to verify")
    print(f"\nIf token is invalid:")
    print(f"1. Go to: https://replicate.com/account/api-tokens")
    print(f"2. Create a new API token")
    print(f"3. Replace in .env file: REPLICATE_API_TOKEN=your_new_token")
    print(f"4. Restart Django server")
else:
    print(f"✗ NO TOKEN FOUND")
    print(f"\nFix:")
    print(f"1. Create/edit .env file in project root")
    print(f"2. Add: REPLICATE_API_TOKEN=your_token_here")
    print(f"3. Get token from: https://replicate.com/account/api-tokens")

print("="*60)
