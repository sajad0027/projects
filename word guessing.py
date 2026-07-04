import random

words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']

word = random.choice(words)
userWordList = []
listOfChange = []

for i in range(len(word)):
    userWordList.append("_")

userWord = "".join(userWordList)

print("Hello, welcome to word guessing game.\nGood luck!")
print(word)
print(userWord)

check = False
numberOfGuess = 1
while not check:
    guess = input(f"Inter your {numberOfGuess} guess (charactor or word): ").lower()
    num = 0
    if len(guess) == 1:
        for i in word:
            if i == guess:
                userWordList[num] = guess
            num += 1
    else:
        if guess == word:
            print(f"Congratulation, you won\nThe word was {word}")
            break

    if userWord == word:
        print(f"Congratulation, you won\nThe word was {word}")
        break

    userWord = "".join(userWordList)
    print(userWord)
    numberOfGuess += 1
    if numberOfGuess == 10:
        guess = input("Inter your last guess (word): ").lower()
        if guess == word:
            print(f"Congratulation, you won\nThe word was {word}")
            break
        else:
            print("Ops, you lost")
            break