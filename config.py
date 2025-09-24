# Configuration settings for the Board Game Q&A app

# Model settings
MODEL_NAME = "distilbert/distilbert-base-cased-distilled-squad"
MAX_CHUNK_LENGTH = 400
CHUNK_OVERLAP = 50

# UI settings
PAGE_TITLE = "Board Game Manual Q&A"
PAGE_ICON = "🎲"

# Example questions
EXAMPLE_QUESTIONS = [
    "How many players can play this game?",
    "What is the age recommendation?",
    "How long does a typical game last?",
    "How do you win the game?",
    "What are the setup instructions?",
    "What happens when you roll a six?",
    "How do you move pieces on the board?",
    "What are the different types of cards?",
    "How do you start the game?",
    "What are the victory conditions?"
]

# Confidence thresholds
HIGH_CONFIDENCE = 0.7
MEDIUM_CONFIDENCE = 0.4
