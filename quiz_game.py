STUDENT_NAME = "SHRIYANSH ANIL GULAVE"
ROLL_NO = "2126UDSM1083"

QUESTIONS = [
    {
        "question": "Who created the Python programming language?",
        "options": {"A": "James Gosling", "B": "Guido van Rossum",
                    "C": "Dennis Ritchie", "D": "Bjarne Stroustrup"},
        "answer": "B",
    },
    {
        "question": "In which year was Python first released publicly (version 0.9.0)?",
        "options": {"A": "1985", "B": "1991", "C": "1995", "D": "2000"},
        "answer": "B",
    },
    {
        "question": "The name 'Python' was inspired by which of these?",
        "options": {"A": "The python snake", "B": "A Greek myth",
                    "C": "Monty Python's Flying Circus", "D": "A programming book"},
        "answer": "C",
    },
    {
        "question": "Which of these is a feature of Python?",
        "options": {"A": "Interpreted and dynamically typed",
                    "B": "Needs a compiler step before every run",
                    "C": "Uses curly braces {} to define blocks",
                    "D": "Must declare variable types explicitly"},
        "answer": "A",
    },
    {
        "question": "How does Python mark a block of code (like the body of an if)?",
        "options": {"A": "Curly braces { }", "B": "Indentation",
                    "C": "begin / end keywords", "D": "Semicolons ;"},
        "answer": "B",
    },
    {
        "question": "Which function is used to read text typed by the user?",
        "options": {"A": "scan()", "B": "read()", "C": "input()", "D": "get()"},
        "answer": "C",
    },
    {
        "question": "What is the data type of the value 3.14 in Python?",
        "options": {"A": "int", "B": "str", "C": "float", "D": "decimal"},
        "answer": "C",
    },
    {
        "question": "What does the expression 7 // 2 evaluate to?",
        "options": {"A": "3.5", "B": "3", "C": "4", "D": "1"},
        "answer": "B",
    },
    {
        "question": "Which symbol starts a single-line comment in Python?",
        "options": {"A": "//", "B": "/*", "C": "#", "D": "--"},
        "answer": "C",
    },
    {
        "question": "Which loop keeps running as long as its condition is True?",
        "options": {"A": "while", "B": "for each", "C": "repeat", "D": "loop"},
        "answer": "A",
    },
]


def ask_question(number, total, item):
    print(f"\nQuestion {number}/{total}: {item['question']}")
    for letter, text in item["options"].items():
        print(f"   {letter}) {text}")

    while True:
        choice = input("Your answer (A/B/C/D): ").strip().upper()
        if choice in item["options"]:
            break
        print("Please type only A, B, C or D.")

    if choice == item["answer"]:
        print("Correct!")
        return True
    elif choice != item["answer"]:
        right_text = item["options"][item["answer"]]
        print(f"Incorrect. The right answer was {item['answer']}) {right_text}")
        return False
    else:
        return False


def final_message(score, total):
    percent = score / total * 100
    if percent >= 80:
        return "Excellent job! You really know your Python history and basics."
    elif percent >= 50:
        return "Good effort! A little more revision and you will be a pro."
    else:
        return "You need more practice. Re-read the Unit 1 notes and try again!"


def play_round(name):
    score = 0
    total = len(QUESTIONS)
    for number, item in enumerate(QUESTIONS, start=1):
        if ask_question(number, total, item):
            score += 1
    print("\n" + "=" * 50)
    print(f"{name}, your final score: {score} / {total}")
    print(final_message(score, total))
    print("=" * 50)
    return score


def main():
    print("=" * 50)
    print("   WELCOME TO THE PYTHON PIONEER QUIZ")
    print(f"   Name   : {STUDENT_NAME}")
    print(f"   Roll No: {ROLL_NO}")
    print("=" * 50)
    name = input("What is your name? ").strip().title()
    if name == "":
        name = "Player"
    print(f"\nHello, {name}! Answer each question by typing A, B, C or D.")
    print("Each correct answer gives you 1 point. Good luck!")

    best_score = 0
    playing = True
    while playing:
        score = play_round(name)
        if score > best_score:
            best_score = score

        while True:
            again = input("\nWould you like to play again? (yes/no): ").strip().lower()
            if again in ("yes", "y"):
                print("\nNew game started. Your score has been reset to 0.")
                break
            elif again in ("no", "n"):
                playing = False
                break
            else:
                print("Please type 'yes' or 'no'.")

    print(f"\nThanks for playing, {name}! Your best score was {best_score} / {len(QUESTIONS)}.")


if __name__ == "__main__":
    main()
