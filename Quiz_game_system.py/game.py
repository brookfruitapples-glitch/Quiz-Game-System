from questionaire import questions
import random
def get_user_answer():
    while True:
        answer = input("Your answer (A/B/C/D): ").upper()
        if answer in [ "A", "B", "C", "D"]:
            return answer
        else:
            print("❌ Invalid input! Please enter A, B, C, or D.")
    
def start_quiz():
    score = 0
    total_questions = len(questions)

    asked_question = [] # To track which questions were already asked

    while len(asked_question) < total_questions:
        # Pick random question index
        q_index = random.randint(0, total_questions - 1)
        if q_index in asked_question:
            continue # Skip if already asked
        asked_question.append(q_index)
        q = questions[q_index]

        print(f"\nQuestion {len(asked_question)} of {total_questions}")
        print(q["question"])

        for opt in q["options"]:
            print(opt)
        answer = get_user_answer()
        if answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! correct answer is : {q['answer']}")
    percentage = (score / total_questions) * 100
    print("\nQuiz Finished!")
    print(f"Your Score: {score}/{total_questions}")
    print(f"Percentage: {percentage}%")
    if percentage >= 50:
        print("✅ You pass!")
    else
        print("❌ You failed!")
while True:
    print("=== Quiz Game ===")
    print("\n1. Start\n2. Exit")
    options = input("Choose an option.")
    if options == "1":
        start_quiz()
    elif options == "2":
        print("👋 Goodbye!")
    else:
        print("❌ Invalid option! Enter 1 or 2.")
