print("🤖 Hello! I am your simple chatbot")
print("Type 'bye' to exit")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! How are you? 😊")

    elif user_input == "how are you":
        print("Bot: I am fine, thank you! What about you?")

    elif user_input == "what is your name":
        print("Bot: I am a simple Python chatbot 🤖")

    elif user_input == "what is machine learning":
        print("Bot: Machine Learning is a part of AI where systems learn from data 📊")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that 🤔")