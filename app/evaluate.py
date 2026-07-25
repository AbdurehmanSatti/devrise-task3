import time
from chatbot import get_bot_response, preprocess_text

# A set of test questions covering different intents
test_questions = [
    "Hi, I need some help",
    "What is your return policy?",
    "Do you ship internationally and how much does shipping cost?",
    "What time do you open?",
    "Can you explain what a black hole is?",
    "My headphones arrived broken",
]

print(f"{'Question':<55} {'Time (s)':<10} {'Tokens':<8}")
print("-" * 75)

total_time = 0

for question in test_questions:
    start = time.time()
    response = get_bot_response(question)
    elapsed = time.time() - start
    total_time += elapsed

    tokens = preprocess_text(question)

    print(f"{question:<55} {elapsed:<10.2f} {len(tokens):<8}")

average_time = total_time / len(test_questions)
print("-" * 75)
print(f"Average response time: {average_time:.2f} seconds")
print(f"Total questions tested: {len(test_questions)}")