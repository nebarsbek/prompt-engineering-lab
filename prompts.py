# This file contains different prompt strategies

ZERO_SHOT_PROMPT = """
Classify the sentiment of the following text as Positive, Neutral or Negative.

Text:
"{text}"
"""

FEW_SHOT_PROMPT = """
Classify the sentiment of the following text.

Examples:
Text: "I love this product"
Sentiment: Positive

Text: "It is okay, nothing special"
Sentiment: Neutral

Text: "This is the worst service ever"
Sentiment: Negative

Now classify:
Text: "{text}"
"""

STRUCTURED_PROMPT = """
You are an AI assistant for sentiment analysis.

Task:
- Analyze the sentiment of the input text.
- Return ONLY one word: Positive, Neutral or Negative.

Input:
{text}
"""
