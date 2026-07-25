# TechNest Support Chatbot

**DevRise Internship Program | Batch 1 (2026) | AI & ML Domain — Task 3 (Final Project)**

## Project Overview

This project is a conversational AI support chatbot for TechNest, a fictional electronics store. It's built 
using NLTK for text preprocessing and Google's Gemini API for generating responses, with a Streamlit web 
interface for the chat experience.

Unlike a basic rule-based bot, this chatbot can:
- Answer store-specific questions accurately, grounded in real store data (hours, returns, shipping, 
  payment methods, etc.)
- Handle general, open-domain questions naturally, since it's powered by an actual language model rather 
  than fixed pattern matching

## Tech Stack

- **Python**
- **NLTK** — tokenization, stopword removal, stemming
- **Google Gemini API** — response generation
- **Streamlit** — web chat interface
- **python-dotenv** — secure API key handling

## Project Structure

devrise-task3/
├── README.md
├── architecture.md
├── performance_report.md
├── requirements.txt
├── .env (not included in repo — see setup below)
├── .gitignore
├── data/
│ └── intents.json
├── app/
│ ├── app.py
│ ├── chatbot.py
│ └── evaluate.py
└── screenshots/
├── screenshot_1
├── screenshot_2
├── screenshot_3
└── screenshot_4

## Setup Instructions

1. **Clone the repository**

git clone <your-repo-url>
cd devrise-task3

2. **Install dependencies**

pip install -r requirements.txt

3. **Get a free Gemini API key**
   - Go to https://aistudio.google.com/app/apikey
   - Create a key with your Google account

4. **Create a `.env` file** in the main project folder with:

GEMINI_API_KEY= key

5. **Run the app**

cd app
streamlit run app.py

## How It Works

- The user types a message in the Streamlit interface
- The message is preprocessed with NLTK (tokenized, cleaned, stemmed) for logging/analysis purposes
- A system prompt built from `data/intents.json` grounds the chatbot in real store facts
- The message is sent to the Gemini API along with this context
- The response is displayed in the chat, and the conversation is kept in session state

See `architecture.md` for a full breakdown of the data flow.

## Evaluation

See `performance_report.md` for response time testing and coverage analysis across store-specific and 
open-domain questions. Average response time across 6 test questions was 3.34 seconds.

## Notes

This was built as the Final Project (Task 3) for the DevRise AI/ML internship, 8-week track (Batch 1, 2026).

— Abdur Rehman