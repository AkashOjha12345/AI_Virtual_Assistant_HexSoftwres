response = {
    "hello": "Hello! How can i help you today?",
    "hi": "Hi there!",
    "how are you": "I'm doing great, thank you for asking!",
    "bye": "Goodbye! Have a great day!"
}

def get_response(user_message):
    message = user_message.lower()

    for key in response:
        if key in message:
            return response[key]
    return "I'm sorry, I didn't understand that."