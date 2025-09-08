import random

# List of questions and answers
questions = [
    {
        "question": "What is the capital of Pakistan?",
        "options": ["a) Lahore", "b) Islamabad", "c) Karachi", "d) Quetta"],
        "answer": "b"
    },
    {
        "question": "Who is known as the Father of Computer?",
        "options": ["a) Charles Babbage", "b) Isaac Newton", "c) Alan Turing", "d) Albert Einstein"],
        "answer": "a"
    },
    {
        "question": "Which is the largest planet in our solar system?",
        "options": ["a) Earth", "b) Jupiter", "c) Mars", "d) Venus"],
        "answer": "b"
    },
    {
        "question": "5 + 7 = ?",
        "options": ["a) 10", "b) 11", "c) 12", "d) 13"],
        "answer": "c"
    },
    {
        "question": "Which programming language is most used in AI?",
        "options": ["a) Java", "b) C++", "c) Python", "d) Ruby"],
        "answer": "c"
    }
]

# Shuffle questions for randomness
random.shuffle(questions)

score = 0

print("🎉 Welcome to the Python Quiz Game 🎉")
print("Answer the following questions by typing a, b, c, or d.\n")

# Ask each question
for q in questions:
    print(q["question"])
    for option in q["options"]:
        print(option)
    
    answer = input("Your answer: ").lower()
    
    if answer == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer was {q['answer']}.\n")

# Final result
total_questions = len(questions)
percentage = (score / total_questions) * 100

print("📊 Quiz Finished!")
print(f"Your Score: {score}/{total_questions}")
print(f"Percentage: {percentage:.2f}%")

if percentage == 100:
    print("🌟 Excellent! You got all answers correct!")
elif percentage >= 60:
    print("👍 Good job! Keep learning.")
else:
    print("😢 Better luck next time. Keep practicing!")
