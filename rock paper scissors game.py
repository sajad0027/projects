"""
2 player
3 choices
same choice are draw
rock > scissors
scissors > paper
paper > rock
who ever reach 3 point win
"""

import random

choices = ["rock", "paper", "scissors"]
print("Hello, welcome to Rock Paper Scissors game\nLets start the game")
playerPoint = 0
computerPoint = 0

while 1:

    for i, choice in enumerate(choices):
        print(i + 1, choice.upper())
    try:
        player = choices[int(input("choose the number you want to play: ")) + -1]
        computer = random.choice(choices)
        print(f"player choose is {player.upper()} and computer choose is {computer.upper()}")
        
        if player == computer:
            print(f"Result: Draw")

        elif player == "rock":
            if computer == "scissors":
                print("Player won")
                playerPoint += 1    
            else:
                print("Computer won")
                computerPoint += 1
    
        elif player == "paper":
            if computer == "rock":
                print("Player won")
                playerPoint += 1    
            else:
                print("Computer won")
                computerPoint += 1
    
        elif player == "scissors":
            if computer == "paper":
                print("Player won")
                playerPoint += 1    
            else:
                print("Computer won")
                computerPoint += 1
    except:
        print("You can just enter your choose's number")
        continue
    
    print(f"Player Point: {playerPoint}\nComputer Point: {computerPoint}")
    
    if playerPoint == 3:
        print("Congratulation, you won")
        break
    elif computerPoint == 3:
        print("Ops, you lost")
        break