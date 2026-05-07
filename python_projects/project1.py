import random

questions = {
    "which data type is used to store True or False values?": "boolean",
    "How do you create a virtual enivronment in python?": "python -m venv env_name",
    "what is the keyword to define a function in python?": "def",
    "what is the correct file extension for python files?": ".py",
    "what is the symbol is used to comment in python?": "#",
    "what is the output of 3**2 in python?": "9"
}

def python_quiz_game():
    questions_list = list(questions.keys())
    total_questions = 6
    score = 0

    selected_questions = random.sample(questions_list, total_questions)
    for idx, question in enumerate(selected_questions):
        print(f"{idx + 1}. {question}")
        user_answer = input("your answer: ").lower().strip()
        correct_answer = questions[question]

        if user_answer == correct_answer.lower():
            print("correct!\n")
            score += 1
        else:
            print(f"wrong. The correct answer is: {correct_answer}.\n")        


python_quiz_game()