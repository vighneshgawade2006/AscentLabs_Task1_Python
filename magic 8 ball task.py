import random
answers = ["yes, definitely", "Ask again lateer", "No chance", "Maybe" ,]
print("Welcom to Magic 8-Ball")
while True:
    q = input("Ask a question (or type quit to stop): ")
    if q == "quit":
        print("Goodbye")
        break
    else:
        answer = random.choice(answers)
        print(answer)
        
