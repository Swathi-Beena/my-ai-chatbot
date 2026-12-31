print("Hello Swathii, I am your Chatbot")
answers={
    "hello":"Hello Swathii! How can i help you?",
    "what is ai": "AI means Artificial Intelligence.",
    "how are you": "I am fine, Swathii! How are you?",
    "your name": "My name is swathii Chatbot"
}
while True:
    question=input("Ask me something:").lower().replace("?","")
    if question == "bye":
        print("Bye Swathii!")
        break
    elif question in answers:
        print(answers[question])
    else:
        print("Sorry, i don't know that yet.")