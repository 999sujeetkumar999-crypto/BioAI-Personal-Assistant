
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key missing!")

# Initialize BioAI
client = genai.Client(api_key=api_key)

print("=" * 40)
print("       BIOAI PERSONAL ASSISTANT")
print("=" * 40)

try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Hello! Introduce yourself as BioAI, my personal AI assistant."
    )

    print("\nBIOAI:", response.text)

except Exception as e:
    print("\nError:", e)
