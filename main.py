import random

print("===== HAND CRICKET GAME =====")

player = input("Enter your name: ")
print(f"\nWelcome {player}!")

choice = input("Choose Bat or Bowl: ").lower()

while choice not in ["bat", "bowl"]:
    choice = input("Please enter only Bat or Bowl: ").lower()

player_score = 0
computer_score = 0


# FUNCTION FOR SAFE INPUT
def get_number():
    while True:
        user = int(input("Enter a number (1-6): "))

        if 1 <= user <= 6:
            return user
        else:
            print("Invalid input! Enter numbers from 1 to 6 only.")


# PLAYER BATTING
if choice == "bat":

    print("\nYou are batting first!")

    while True:

        user = get_number()
        comp = random.randint(1, 6)

        print("Computer chose:", comp)

        if user == comp:
            print("You are OUT!")
            break

        player_score += user
        print("Your score:", player_score)

    print("\nComputer needs", player_score + 1, "runs to win")

    while True:

        user = get_number()
        comp = random.randint(1, 6)

        print("Computer chose:", comp)

        if user == comp:
            print("Computer is OUT!")
            break

        computer_score += comp
        print("Computer score:", computer_score)

        if computer_score > player_score:
            break


# PLAYER BOWLING
else:

    print("\nYou are bowling first!")

    while True:

        user = get_number()
        comp = random.randint(1, 6)

        print("Computer chose:", comp)

        if user == comp:
            print("Computer is OUT!")
            break

        computer_score += comp
        print("Computer score:", computer_score)

    print("\nYou need", computer_score + 1, "runs to win")

    while True:

        user = get_number()
        comp = random.randint(1, 6)

        print("Computer chose:", comp)

        if user == comp:
            print("You are OUT!")
            break

        player_score += user
        print("Your score:", player_score)

        if player_score > computer_score:
            break


# RESULT
print("\n===== RESULT =====")

print(player, "Score:", player_score)
print("Computer Score:", computer_score)

if player_score > computer_score:
    print(player, "wins!")

elif computer_score > player_score:
    print("Computer wins!")

else:
    print("Match Draw!")