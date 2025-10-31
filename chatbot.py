# Simple Rule-Based Chatbot using if-else

def chatbot():
    print(" Chatbot: Hello! I'm your NLP chatbot. Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if "hello" in user_input or "hi" in user_input:
            print(" Chatbot: Hello there! How can I help you today?")

        elif "your name" in user_input:
            print(" Chatbot: I'm a simple chatbot created using Python if-else statements!")

        elif "how are you" in user_input:
            print(" Chatbot: I'm just a program, but I'm doing great! How about you?")

        elif "time" in user_input:
            from datetime import datetime
            print(" Chatbot: The current time is", datetime.now().strftime("%H:%M:%S"))

        elif "date" in user_input:
            from datetime import date
            print(" Chatbot: Today's date is", date.today())

        elif "weather" in user_input:
            print(" Chatbot: I'm not connected to the internet, but I hope it's nice where you are!")

        elif "bye" in user_input or "exit" in user_input:
            print(" Chatbot: Goodbye! Have a great day! 👋")
            break

        else:
            print(" Chatbot: I'm not sure I understand. Can you rephrase that?")

# Run the chatbot
if __name__ == "__main__":
    chatbot()
