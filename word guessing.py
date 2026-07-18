import random

words = ['cloud', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']

word = random.choice(words)
userguesses = ""

print("Hello, welcome to word guessing game.\nGood luck!")
check = False
guessCount = 1
while not check:
    guess = input(f"Inter your {guessCount} guess (charactor or word): ").lower()

    if len(guess) == 1:
        if guess in word and guess not in userguesses:
            userguesses += guess
    else:
        if guess == word:
            print(f"Congratulation, you won\nThe word was {word}")
            break

    check = True
    for char in word:
        if char in userguesses:
            print(char, end=" ")
        else:
            print("_", end=" ")
            check = False
    print("\n")
    if check == True:
        print(f"Congratulation, you won\nThe word was {word}")
        break
    
    guessCount += 1
    if guessCount == 10:
        guess = input("Inter your last guess (word): ").lower()
        if guess == word:
            print(f"Congratulation, you won\nThe word was {word}")
            break
        else:
            print(f"Ops, you lost\nThe word was {word}")
            break