import random

questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "which data types are used for storing whole numbers ?",
        "options": ["int", "float", "char", "bool"],
        "answer": "int"
    },
    {
        "question": "Which keyword is used to create a function?",
        "options": ["func", "def", "function", "create"],
        "answer": "def"
    },
    {
        "question": "What is 5 * 2?",
        "options": ["5", "10", "15", "20"],
        "answer": "10"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "@", "$"],
        "answer": "#"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "bool", "float"],
        "answer": "bool"
    },
    {
        "question": "Which method adds an item to a list?",
        "options": ["add()", "append()", "insert()", "push()"],
        "answer": "append()"
    },
    {
        "question": "What is 10 / 2?",
        "options": ["2", "5", "10", "20"],
        "answer": "5"
    },
    {
        "question": "Which function is used to take input?",
        "options": ["print()", "input()", "get()", "scan()"],
        "answer": "input()"
    },
    {
        "question": "Which loop is commonly used to go through a list?",
        "options": ["if", "for", "def", "class"],
        "answer": "for"
    }
]

random.shuffle(questions)

name = input("Enter your name: ")

print("\n================================")
print("       PYTHON QUIZ GAME")
print("================================")

print("Hello", name)

score = 0

for i in range(len(questions)):

    print("\nQuestion", i + 1)
    print(questions[i]["question"])

    print("A.", questions[i]["options"][0])
    print("B.", questions[i]["options"][1])
    print("C.", questions[i]["options"][2])
    print("D.", questions[i]["options"][3])

    answer = input("Your answer: ")

    if answer.upper() == "A":
        selected = questions[i]["options"][0]
    elif answer.upper() == "B":
        selected = questions[i]["options"][1]
    elif answer.upper() == "C":
        selected = questions[i]["options"][2]
    elif answer.upper() == "D":
        selected = questions[i]["options"][3]
    else:
        selected = ""

    if selected == questions[i]["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

percentage = (score / 10) * 100

print("\n================================")
print("       QUIZ COMPLETED!")
print("================================")

print("Player:", name)
print("Score:", score, "/ 10")
print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent!")
elif percentage >= 50:
    print("Good job!")
else:
    print("Keep practicing!")