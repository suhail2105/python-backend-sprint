count = 1
score = 0
questions = []
options = []
right = []
while True:
    question = input(f"Input your question {count}(or type 'exit' to finish): ").strip()
    if(question.lower() == "exit"):
        break
    count += 1
    print("Input the options for the question")
    optionA = input("A: ")
    optionB = input("B: ")
    optionC = input("C: ")
    optionD = input("D: ")
    while True:
        correct = input("input the right option: ").strip().upper()
        if correct in ('A', 'B', 'C', 'D'):
            break
        print("Invalid choice")
    questions.append(question)
    options.append([optionA, optionB, optionC, optionD])
    right.append(correct)

print("--------QUIZ--------")
print()
labels = ['A','B', 'C', 'D']
for i in range(len(questions)):
    print(f"{i+1}) {questions[i]}")
    for j in range(4):
        print(f"{labels[j]}: {options[i][j]}")
    while True:
        choice = input("Input the option(A, B, C, D): ").strip().upper()
        if(choice in labels):
            break
        print("Invalid choice !")
    if(choice == right[i]):
        score+=1

print(f"\nYour score is {score}/{len(questions)}")
print("The correct options are")
for i in range(len(right)):
    print(right[i], end = " ")