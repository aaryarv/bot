import random
import string

responses = {
    "greeting": ["Hello!", "Hi there!", "Hey!", "Hi! How can I help you?"],
    "goodbye": ["Bye!", "See you later!", "Goodbye!"],
    "thanks": ["You're welcome!", "No problem!", "Anytime!"],
    "name": ["I am a Chatbot created by OpenAI.", "I am your friendly chatbot."],
    "default": ["Sorry, I don't understand.", "Can you rephrase?", "I'm not sure about that."]
}

keywords = {
    "greeting": ["hello", "hi", "hey", "greetings"],
    "goodbye": ["bye", "goodbye", "see you"],
    "thanks": ["thanks", "thank you"],
    "name": ["your name", "who are you"]
}

def preprocess(sentence):
    sentence = sentence.lower()
    tokens = sentence.split()  # simple split instead of nltk tokenizer
    tokens = [word.strip(string.punctuation) for word in tokens]
    return tokens

def get_intent(user_input):
    tokens = preprocess(user_input)
    for intent, kw_list in keywords.items():
        for kw in kw_list:
            if kw in ' '.join(tokens):
                return intent
    return "default"

def chatbot_response(user_input):
    intent = get_intent(user_input)
    return random.choice(responses[intent])

def chat():
    print("Chatbot: Hello! Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("Chatbot: Goodbye!")
            break
        response = chatbot_response(user_input)
        print("Chatbot:", response)

if __name__ == "__main__":
    chat()
