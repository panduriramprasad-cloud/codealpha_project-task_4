def start_chatbot():
    print("Chatbot: Hi there! I am a simple rule-based chatbot. Type 'quit' or 'exit' to stop talking to me.")
    
    while True:
        user_input = input("You: ").strip().lower()
        
        # Exit condition
        if user_input in ["quit", "exit", "bye", "goodbye"]:
            print("Chatbot: Goodbye! Have a great day!")
            break
            
        # Rule-based responses using if-elif
        if "hello" in user_input or "hi" in user_input or "hey" in user_input:
            print("Chatbot: Hi! How can I help you today?")
            
        elif "how are you" in user_input:
            print("Chatbot: I'm fine, thanks! I am just a simple Python script, so I don't have feelings, but I'm doing great.")
            
        elif "your name" in user_input:
            print("Chatbot: I am the CodeAlpha Intern Bot.")
            
        elif "help" in user_input:
            print("Chatbot: I can respond to basic greetings, ask how you are, and tell you my name. Try saying 'hello'!")
            
        elif "weather" in user_input:
            print("Chatbot: I'm not connected to the internet, so I can't check the weather. It's always sunny in the terminal, though!")
            
        else:
            print("Chatbot: I'm sorry, I don't understand that. I only know basic predefined replies.")

if __name__ == "__main__":
    start_chatbot()
