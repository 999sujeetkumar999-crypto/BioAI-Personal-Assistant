
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found!")

# Initialize Gemini
client = genai.Client(api_key=API_KEY)

# Create conversational session
chat = client.chats.create(
    model="gemini-3.5-flash"
)

print("\n🤖 BIOAI PERSONAL ASSISTANT")
print("Type 'exit' to stop the conversation.")
print("-" * 40)

# Continuous conversation
while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("BioAI: Goodbye! See you again.")
        break

    if not user_input:
        continue

    try:
        response = chat.send_message(user_input)

        print("\nBioAI:", response.text)

    except Exception as e:
        print("Error:", e)
