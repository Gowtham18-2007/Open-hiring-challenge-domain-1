# Day 1 – Python, logic and data literacy baseline
# Answer each question. The program records your actual score.
questions = [
    ("Python: What is 8 + 7? ", "15"),
    ("Python: What is 17 % 5? ", "2"),
    ("Logic: Is 24 even or odd? ", "even"),
    ("Logic: What is the largest of 12, 45 and 30? ", "45"),
    ("Data literacy: In [10, 20, 30], how many values are there? ", "3"),
]
score = 0
for number, (prompt, expected) in enumerate(questions, start=1):
    answer = input(f"{number}. {prompt}").strip().lower()
    if answer == expected:
        print("Correct")
        score += 1
    else:
        print(f"Not quite. Expected answer: {expected}")
print(f"\nYour actual baseline score: {score}/{len(questions)}")
print("Record this score and your reflections in assessment_results.md")
