# import json

# # Load questions from JSON file
# with open("question.json", "r") as f:
#     question = json.load(f)

import csv
from collections import defaultdict

questions = defaultdict(dict)

# Load questions from CSV
with open("question.csv", "r") as f:
    reader = csv.DictReader(f)
    q_num = 1
    for row in reader:
        difficulty = row["difficulty"].capitalize()
        questions[difficulty][f"question{q_num}"] = {
            "question": row["question"],
            "options": row["options"].split(";"),
            "answer": row["answer"]
        }
        q_num += 1


score = 0
difficulty = input("Choose a difficulty level (Easy, Medium, Hard): ").strip().title()
if difficulty not in questions:
    print("Invalid difficulty level. Please choose Easy, Medium, or Hard.")
    exit()
selected_questions = questions[difficulty]

for key, value in selected_questions.items():
    print(value["question"])
    for option in value["options"]:
        print(option)
    user_answer = input("Enter your answer (A, B, C, or D): ").strip().upper()
    if user_answer == value["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is {value['answer']}.")
print(f"Your total score is {score}/{len(selected_questions)}")