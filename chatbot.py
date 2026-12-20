def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey", "hii"]:
        return "Hi! Nice to meet you."
    elif "how are you" in user_input:
        return "I' m fine, thanks! how about you?"

    elif "i am fine" in user_input:
        return "That's great! keep smiling."

    else: 
        return "Sorry, I don't understand."

def main():
    print("WElcome to basic Chatbot!")
    while True:
        user_input = input("You: ")

        if user_input.strip() == "":
           print("Bot: Please type something.")
           continue

        if user_input.lower(). strip() in["bye", "goodbye",  "exit", "quit" ]:
           print("Bot: Goodbye!")
           break
                
        response = chatbot_response(user_input)
        print("Bot: ", response, "\n") 

if __name__ == "__main__":
    main()  
    