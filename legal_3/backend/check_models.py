"""Script to check available Gemini models"""
import os
import sys
import warnings
warnings.filterwarnings('ignore')

import google.generativeai as genai

api_key = os.getenv("GOOGLE_API_KEY", "AIzaSyDB3EjmFfDWragMk0fcrdT115emnlWIQgk")
genai.configure(api_key=api_key)

print("Checking available models...\n")
try:
    models = genai.list_models()
    print("Available models with generateContent support:")
    print("-" * 60)
    for model in models:
        if 'generateContent' in model.supported_generation_methods:
            model_name = model.name.split('/')[-1]  # Get just the model name
            print(f"  [OK] {model_name}")
            print(f"    Full name: {model.name}")
            if hasattr(model, 'display_name'):
                print(f"    Display name: {model.display_name}")
            print()
except Exception as e:
    print(f"Error listing models: {e}")

print("\nTesting model creation...")
test_models = ["gemini-pro", "gemini-1.5-pro", "gemini-1.5-flash"]
for model_name in test_models:
    try:
        model = genai.GenerativeModel(model_name)
        print(f"  [OK] {model_name} - WORKS")
    except Exception as e:
        error_msg = str(e)[:80].replace('\n', ' ')
        print(f"  [FAIL] {model_name} - {error_msg}")

