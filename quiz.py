import json
import time

def load_questions():
    with open("questions.json", "r") as file:
        return json.load(file)

def display_quizzes(quizzes):
    print("\nAvailable Quizzes:")
    for i, quiz in enumerate(quizzes, start=1):
        print(f"{i}. {quiz}")

def start_quiz(quiz_name, questions):
    score = 0
    total = len(questions)
    start_time = time.time()
    time_limit = 60  # seconds

    for index, q in enumerate(questions, start=1):
        print(f"\nQ{index}. {q['question']}")
        for i, option in enumerate(q["options"], start=1):
            print(f"{i}. {option}")

        try:
            answer = int(input("Your answer (1-4): "))
            if answer == q["answer"]:
                score += 1
        except ValueError:
            print("Invalid input. Question skipped.")

        if time.time() - start_time > time_limit:
            print("\n⏰ Time's up!")
            break

    return score, total

def show_result(score, total):
    print("\n📊 Quiz Result")
    print("----------------")
    print(f"Total Questions: {total}")
    print(f"Correct Answers: {score}")
    print(f"Score: {(score/total)*100:.2f}%")

def main():
    quizzes = load_questions()
    quiz_names = list(quizzes.keys())

    display_quizzes(quiz_names)

    try:
        choice = int(input("\nSelect quiz number: ")) - 1
        selected_quiz = quiz_names[choice]
    except (ValueError, IndexError):
        print("Invalid selection!")
        return

    print(f"\nStarting '{selected_quiz}' Quiz...")
    score, total = start_quiz(selected_quiz, quizzes[selected_quiz])
    show_result(score, total)

    replay = input("\nDo you want to try another quiz? (y/n): ").lower()
    if replay == "y":
        main()
    else:
        print("Thank you for playing! 😊")

main()
