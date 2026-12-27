from random import randint

playing_status = True
playing_count = 0
computer_choice = randint(1, 100)

while playing_status:
    user_choice = int(input("Input any number (1~100) : "))
    playing_count += 1

    if user_choice == computer_choice:
        print(f"Excellent! You have solved this program with {playing_count} tries!")
        playing_status = False
    elif user_choice > computer_choice:
        print("Too high!")
    elif user_choice < computer_choice:
        print("Too low!")