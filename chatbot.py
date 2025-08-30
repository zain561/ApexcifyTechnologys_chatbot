import random
import json
import os

# File name for storing responses
FILE_NAME = "responses.json"

# Load responses from JSON file or create empty if not exists
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        response = json.load(f)
else:
    response = {}

def save_responses():
    """Save updated responses back to JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(response, f, indent=4, ensure_ascii=False)

def chatbot():
    print("Hey Welcome! How can I help you? (Type 'bye' to exit)")

    while True:
        user = input("You: ").lower().strip()

        if user in response:
            print("Chatbot:", random.choice(response[user]))
        elif "bye" in user:
            print("Chatbot:", random.choice(response.get("bye", ["Goodbye! 👋"])))
            break
        else:
            print("ChatBot: Sorry, I don’t understand that yet.")
            choice = input("👉 Do you want to teach me how to respond? (yes/no): ").lower().strip()
            if choice == "yes":
                new_reply = input("Please type the response I should give: ")
                if user not in response:
                    response[user] = []
                response[user].append(new_reply)
                save_responses()
                print("✅ Thanks! I’ve learned a new response.")

chatbot()
