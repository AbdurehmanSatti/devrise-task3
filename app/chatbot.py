import os
import json
from dotenv import load_dotenv
from google import genai
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Load our store's knowledge base
with open("../data/intents.json", "r") as f:
    intents_data = json.load(f)

# Set up NLTK tools
stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()


def preprocess_text(text):
    """
    Cleans and tokenizes user input:
    - lowercase
    - tokenize into words
    - remove stopwords
    - apply stemming
    Returns the list of processed tokens (used for logging/analysis).
    """
    tokens = word_tokenize(text.lower())
    filtered = [stemmer.stem(word) for word in tokens if word.isalpha() and word not in stop_words]
    return filtered


def build_system_prompt():
    """
    Builds a system prompt that grounds Gemini's answers in TechNest's
    actual store information, pulled from intents.json.
    """
    knowledge_lines = []
    for intent in intents_data["intents"]:
        if intent["tag"] != "fallback":
            knowledge_lines.append(f"- {intent['tag']}: {intent['responses'][0]}")

    knowledge_text = "\n".join(knowledge_lines)

    system_prompt = f"""You are TechNest's customer support assistant, a fictional electronics store.
Use the following store information to answer store-related questions accurately:

{knowledge_text}

If the user asks something unrelated to the store, respond naturally and helpfully like a 
smart general-purpose assistant. Keep responses friendly, clear, and reasonably concise."""

    return system_prompt


def get_bot_response(user_message, chat_history=None):
    """
    Sends the user's message to Gemini along with the system prompt,
    and returns the generated response text.
    """
    system_prompt = build_system_prompt()

    full_prompt = f"{system_prompt}\n\nUser: {user_message}\nAssistant:"

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=full_prompt
    )

    return response.text


# Quick test when running this file directly
if __name__ == "__main__":
    test_message = "What time does the store open?"
    tokens = preprocess_text(test_message)
    print("Processed tokens:", tokens)

    reply = get_bot_response(test_message)
    print("Bot reply:", reply)