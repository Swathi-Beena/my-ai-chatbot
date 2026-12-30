print("Hello Swathii, I am your Chatbot")
while True:
    question=input("Ask me something:").lower().replace("?","")
    if question == "bye":
        print("Bye Swathii!")
        break
    elif question == "hello":
        print("Hello swathii! How can i help you?")
    elif question == "what is ai":
        print("AI means Artificial Intelligence.")
    else:
        print("Sorry, i don't know that yet.")