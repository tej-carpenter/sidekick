import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print("API KEY:", api_key[:10] + "...")
genai.configure(api_key=api_key)

print("Available Models:")
for m in genai.list_models():
    print(m.name, m.supported_generation_methods)
