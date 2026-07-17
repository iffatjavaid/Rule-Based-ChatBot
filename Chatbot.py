#...............ChatBot Project.........................
responses={"hi":"Hello👋",
           "hello":"Hi there 👋",
           "how are you":"I'm doing great! Thanks for asking.",
           "what is your name":"I'm Chatbot",
           "what can you do":"I can answer simple predefined questions and have a friendly conversation",
           "who created you":"I was created by Iffat Javaid.",
           "thank you":"You're welcome!😊",
           "thanks":"Happy to help!😊"}
def show_help():
    print("\n📝 Available Commands:: ")
    print("- hi")
    print("- hello")
    print("- how are you")
    print("- what is your name")
    print("- what can you do")
    print("- who created you ")
    print("- thank you")
    print("- help")
    print("- bye")
def chatbot():
    print("*"*50)
    print("            🤖Welcome to Chatbot                ")   
    print("*"*50)
    name=input("\nBefore we start, what's your name?").title()
    print(f"\nHello,{name}!👋")
    print("I'm a rule-based Chatbot.")
    print("Type 'help' to see what I can do.")
    print("Type 'bye' anytime to exit.\n")
    while True:
        user=input(f"{name}:").lower().strip()
        if user=="bye":
            print(f"\nBot:Goodbye ,{name}👋")
            print("Hvae a wonderful Day!")
            break
        elif user=="help":
            show_help()
        elif user in responses:
            print("Bot:",responses[user])    
        else:
            print("Bot: Sorry,I don't understand that.")
            print("Type 'help' to see the available Commands.") 
chatbot()         
