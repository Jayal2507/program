import random


original = random.randint(1,50)

print("************Enter between 1 to 50********")

while True:
    choices = int(input("Enter a choices"))
    
    if choices>50:
        print("invalid choices !!")
        break
    elif choices==original:
        print("win !!")
        break
    elif choices>original:
        print("choices is greater from the original number")
    else:
        print("choices is smaller from the original number")
            