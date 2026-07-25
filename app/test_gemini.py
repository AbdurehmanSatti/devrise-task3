import os
from dotenv import load_dotenv
from google import genai

# Load the API key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Create the client
client = genai.Client(api_key=api_key)

# Send a simple test message
response = client.models.generate_content(
    model="gemini-flash-latest",
    contents="Say hello and confirm you're working."
)

print(response.text)