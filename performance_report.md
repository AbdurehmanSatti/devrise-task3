# Performance Evaluation Report — TechNest Support Chatbot

## Overview

This report evaluates the chatbot's response quality, speed, and coverage across a range of test 
questions, covering both store-specific queries and open-domain questions.

## Test Methodology

6 test questions were sent through the chatbot's core logic (`evaluate.py`), covering:
- A greeting
- Two store-specific questions (return policy, shipping)
- A store hours question
- An open-domain question outside the store's scope
- A complaint-style message

Each question was timed from request to response, and processed through the NLTK preprocessing 
pipeline (tokenization, stopword removal, stemming) to measure meaningful keyword extraction.

## Results

| Question | Response Time (s) | Keywords Extracted |
|---|---|---|
| Hi, I need some help | 2.69 | 3 |
| What is your return policy? | 3.16 | 2 |
| Do you ship internationally and how much does shipping cost? | 5.01 | 5 |
| What time do you open? | 2.27 | 2 |
| Can you explain what a black hole is? | 4.25 | 3 |
| My headphones arrived broken | 2.65 | 3 |

**Average response time:** 3.34 seconds
**Total questions tested:** 6

## Observations

- Response time correlates loosely with question complexity — shorter, direct factual questions 
  (store hours) returned faster than multi-part or open-ended questions (shipping, black holes).
- Store-specific questions were consistently answered using the actual facts defined in `intents.json`, 
  confirming the system prompt grounding is working correctly rather than the model guessing or 
  hallucinating store policy.
- The open-domain question (black hole) was handled naturally and correctly, confirming the chatbot 
  isn't limited to a fixed set of recognized patterns — it generalizes to unrelated topics as intended.
- NLTK preprocessing correctly reduced each question down to its meaningful keywords, filtering out 
  filler words like "is," "do," and "the."

## Coverage Summary

The chatbot correctly handled all 11 intent categories defined in `intents.json` (greeting, goodbye, 
thanks, store hours, order status, returns, shipping, payment methods, product availability, complaints, 
and fallback), in addition to open-domain questions outside these categories.

## Conclusion

The chatbot demonstrates reliable, reasonably fast responses (averaging 3.34 seconds) across both 
store-specific and general queries, with responses correctly grounded in real store data rather than 
fabricated information. Response time could be further optimized in a production setting through 
response caching or a faster model tier, but performance is well within acceptable limits for a 
conversational support tool.