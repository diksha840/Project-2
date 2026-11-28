# Ai  Buddy chatbot

print("Namaste! Welcome to your AI Chat Chatbot")
print("You can ask me basic questions.")
print("Type 'bye' to exit from the bot.")
print("Type 'quiz' to start a quiz.")
print("Type 'calculate' to use the calculator.")

responses = {
    "hello": "Hello ! How may I help you?",
    "hi": "Hi! What can I fo for you?",
    "who are you": "I am your Ai chatbot and I am here to help you.",
    "what you can do for me": " I can answer basic questions",
    "what is your name": "My name is AI Study Buddy Chatbot.",
    "are you a human": "No I am not a human. I am your AI assistant."
}

quiz_questions = [
    {
        "question": "What is a list in Python?",
        "answer": "a collection of items"
    },

    {
        "question": "Which keyword creates a function in Python?",
        "answer": "def"
    },

    {
        "question": "What is a dictionary in Python?",
        "answer": "a collection of data in key value pairs"
    }
]

while True:
    user_input = input("You:  ").lower().strip()

    if user_input == "bye":
       print("Goodbye! Have a nice day!")
       break

    if user_input in responses:
        print(responses[user_input])

    elif user_input == "quiz":
        score = 0

        for item in quiz_questions:
            print("\n" + item["question"])
            answer = input("Your answer: ").lower().strip()

            if answer == item["answer"]:
                print("Correct answer!")
                scopre += 1
            else:
                print("Wrong answer!")
                print("Correct answer:", item["answer"])

            print("Your final score:", score, "/" , len(quiz_questions))

    elif user_input == "calculate":
        try:
            num1 = float(input("Enter the first number: "))
            operator = input("Enter operator (+, -, *, /): ").strip()
            num2 = float(input("Enter the second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero.")
                    continue
                result = num1 / num2
            else:
                print("Invalid operator!")
                continue

            print("Answer:", result)

        except ValueError:
            print("Please enter valid numbers.")

    elif any(
        user_input.rstrip(" ?!.") == item["question"].lower().rstrip(" ?!.")
        for item in quiz_questions
    ):
        for item in quiz_questions:
            if user_input.rstrip(" ?!.") == item["question"].lower().rstrip(" ?!."):
                print(item["answer"])
                break

    else:
        print("Sorry, I don't understand that.")

        print("Try 'hello' , 'quiz' , or 'calculate'.")
        
        