"""
Test script to verify .env file is loading correctly
"""
import os
from pathlib import Path

print("=" * 60)
print("Testing .env File Loading")
print("=" * 60)

# Test 1: Check if .env file exists
env_path = Path(__file__).parent / '.env'
print(f"\n1. .env file path: {env_path}")
print(f"   Exists: {env_path.exists()}")

if env_path.exists():
    with open(env_path, 'r') as f:
        content = f.read()
        print(f"   Content preview: {content[:100]}...")

# Test 2: Try to import dotenv
print("\n2. Testing python-dotenv import:")
try:
    from dotenv import load_dotenv
    print("   ✅ python-dotenv is installed")
    
    # Load the .env file
    load_dotenv(dotenv_path=env_path)
    print("   ✅ .env file loaded")
except ImportError as e:
    print(f"   ❌ python-dotenv NOT installed: {e}")
    print("   Run: pip install python-dotenv")

# Test 3: Check environment variables
print("\n3. Environment variables:")
google_api_key = os.environ.get("GOOGLE_API_KEY", "")
print(f"   GOOGLE_API_KEY: {'***' + google_api_key[-10:] if google_api_key else 'NOT SET'}")
print(f"   Length: {len(google_api_key)} characters")
print(f"   Is set: {bool(google_api_key)}")

# Test 4: Load config and check
print("\n4. Testing config.py:")
try:
    import config
    print(f"   GOOGLE_API_KEY: {'***' + config.GOOGLE_API_KEY[-10:] if config.GOOGLE_API_KEY else 'NOT SET'}")
    print(f"   GOOGLE_CSE_ID: {config.GOOGLE_CSE_ID}")
    print(f"   USE_GOOGLE_SEARCH: {config.USE_GOOGLE_SEARCH}")
except Exception as e:
    print(f"   ❌ Error loading config: {e}")

print("\n" + "=" * 60)
print("Test Complete")
print("=" * 60)
