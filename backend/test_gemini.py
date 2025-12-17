"""
Simple test to verify Gemini API connection
"""
import sys
sys.path.insert(0, '.')

from app.config import settings
import google.generativeai as genai

print(f"API Key: {settings.GEMINI_API_KEY[:20]}...")
print(f"Model: {settings.LLM_MODEL}")

try:
    genai.configure(api_key=settings.GEMINI_API_KEY)
    model = genai.GenerativeModel(settings.LLM_MODEL)
    
    print("\nTesting simple request...")
    response = model.generate_content("Say hello in one word")
    print(f"Response: {response.text}")
    print("\n✅ Gemini API is working!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
