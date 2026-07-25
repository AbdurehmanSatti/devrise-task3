# System Architecture — TechNest Support Chatbot

## Overview

This document explains how a user message flows through the system, from input to response.

## Data Flow

User types a message (Streamlit chat input)
│
▼
app.py receives the message
│
▼
chatbot.py → preprocess_text()

- Lowercases the text
- Tokenizes into words (NLTK)
- Removes stopwords
- Applies stemming (used for logging/analysis, not for generating the reply)
│
▼
chatbot.py → build_system_prompt()
- Reads data/intents.json
- Converts store facts (hours, returns, shipping, etc.) into a system prompt that grounds the AI's answers in real data
│
▼
chatbot.py → get_bot_response()
- Combines the system prompt + user's message
- Sends the combined prompt to the Gemini API
│
▼
Gemini API generates a response
- If the question matches store information, it answers using the grounded facts from intents.json
- If the question is unrelated to the store, it answers naturally as a general-purpose assistant
│
▼
Response returns to app.py
│
▼
Streamlit displays the response in the chat window
- Message and timestamp are saved in st.session_state
- This keeps the full conversation visible as the user keeps chatting

## Components

| File | Responsibility |
|---|---|
| `app.py` | Streamlit interface — handles display, user input, session state, sidebar |
| `chatbot.py` | Core logic — preprocessing, prompt building, API communication |
| `data/intents.json` | Store's knowledge base — facts the chatbot is grounded in |
| `.env` | Stores the Gemini API key securely (excluded from GitHub via `.gitignore`) |
| `evaluate.py` | Standalone script for measuring response time and keyword extraction |

## Why this structure

The interface (`app.py`) and the logic (`chatbot.py`) are kept in separate files. This means the chatbot's 
"brain" can be tested and evaluated independently of the UI (see `evaluate.py`), and the interface could be 
swapped out (e.g. for a different UI framework) without touching the underlying logic at all.

Grounding the AI's responses in `intents.json` — rather than letting it answer freely on store-specific 
topics — ensures the bot gives consistent, accurate answers about store policy instead of potentially 
making up incorrect information.