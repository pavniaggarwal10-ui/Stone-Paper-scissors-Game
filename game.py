import random

choices = ["stone", "paper", "scissors"]

while True:
    print("\nStone - Paper - Scissors Game")
    print("1. Play")
    print("2. Exit")

    option = input("Enter your choice: ")

    if option == '1':
        user = input("Enter stone / paper / scissors: ").lower()

        if user not in choices:
            print("Invalid choice")
            continue

        computer = random.choice(choices)

        print("Computer chose:", computer)

        if user == computer:
            print("Draw")

        elif (user == "stone" and computer == "scissors") or \
             (user == "paper" and computer == "stone") or \
             (user == "scissors" and computer == "paper"):
            print("You win")

        else:
            print("You lose")

    elif option == '2':
        print("Exiting game")
        break

    else:
        print("Invalid option")