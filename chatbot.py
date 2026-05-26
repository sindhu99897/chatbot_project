import json
import random
import nltk
from nltk.tokenize import word_tokenize

# Download tokenizer (only first time)
nltk.download('punkt')
nltk.download('punkt_tab')

# Load data
with open('intents.json') as file:
    data = json.load(file)

def get_response(user_input):
    words = word_tokenize(user_input.lower())

    for intent in data['intents']:
        for pattern in intent['patterns']:
            pattern_words = word_tokenize(pattern.lower())

            if any(word in words for word in pattern_words):
                return random.choice(intent['responses'])

    return "Sorry, I don't understand."

print("🤖 Chatbot started (type 'quit' to exit)\n")

while True:
    user = input("You: ")

    if user.lower() == "quit":
        print("Bot: Goodbye!")
        break

    print("Bot:", get_response(user))