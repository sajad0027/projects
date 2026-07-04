import random

print("Hello, welcome to number guessing game.")
print("1- Easy\n2- Medium\n3- Hard")
num = 0
i = 0
while num == 0: # get the range and the target
    try:
        dif = int(input("Enter the number of the dificulty that you want to play: "))
        if dif < 4 and dif > 0:
            if dif == 1:
                num = random.randrange(1, 101)
                print("Ok, let do it\nThe number is between 1 to 100")
            elif dif == 2:
                num = random.randrange(1, 1001)
                print("Ok, let do it\nThe number is between 1 to 1000")
            else:
                num = random.randrange(1, 10001)
                print("Ok, let do it\nThe number is between 1 to 10000")
        else:
            print("you must choose a number between 1 to 3.")
            i += 1
    except:
        print("you must enter number")
        i += 1
    finally:
        if i == 5:
            print("Fuck you stupid")
            num += 1

numberOfGuess = 0
check = False
while not check: # checking the guess
    numberOfGuess += 1
    try:
        guess = int(input(f"enter your {numberOfGuess} guess: "))
        if guess == num:
            check = True
            print(f"Well done, you did it in {numberOfGuess} guess")
        else:
            if guess > num:
                print("go lower")
            else:
                print("go higher")
    except:
        print("You can just enter a number")

    if numberOfGuess == 20:
        print("Nice try, maybe next time")
        print(f"The number was {num}")
        check = True