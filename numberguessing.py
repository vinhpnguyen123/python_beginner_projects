#version 4
import random


def get_int_input(prompt):
    """Keep asking until user enters a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("❌ Invalid input. Please enter a number.")

def play_game(best_score=None):
    print("\n🎮 New Game: Guess the Number!")

    # Ask user for custom range
    lowest = get_int_input("Enter the lowest number: ")
    highest = get_int_input("Enter the highest number: ")

    while highest <= lowest:
        print("⚠️ Highest must be greater than lowest.")
        highest = get_int_input("Enter the highest number: ")

    # Generate number and attempts
    correct_number = random.randint(lowest, highest)
    limit_attempts = random.randint(5, 10)   # You can fix this if you want
    attempts = 0

    print(f"\nI’ve picked a number between {lowest} and {highest}.")
    print(f"You have {limit_attempts} attempts. Good luck!\n")

    # Game loop
    while attempts < limit_attempts:
        guess = get_int_input(f"Attempt {attempts+1}/{limit_attempts} → Enter your guess: ")
        attempts += 1

        if guess > correct_number:
            print("🔽 Try lower")
        elif guess < correct_number:
            print("🔼 Try higher")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            if best_score is None or attempts < best_score:
                best_score = attempts
                print("🏆 New best score!")
            else:
                print(f"⭐ Your best score so far: {best_score} attempts")
            break
    else:
        print(f"❌ Out of attempts! The correct number was {correct_number}.")

    return best_score

# Main loop
best_score = None
if best_score:
    print(f"⭐ Welcome back! Your best score is {best_score} attempts.")
else:
    print("👋 Welcome! No best score yet — be the first to set one!")
while True:
    best_score = play_game(best_score)
    play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
    if play_again != "y":
        print("👋 Thanks for playing! Your best score was:",
              best_score if best_score else "No wins yet.")
        break


#version 3
'''
import random

def get_int_input(prompt):
    """Keep asking until user enters a valid integer."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("❌ Invalid input. Please enter a number.")

def play_game(best_score=None):
    print("\n🎮 New Game: Guess the Number!")

    # Ask user for custom range
    lowest = get_int_input("Enter the lowest number: ")
    highest = get_int_input("Enter the highest number: ")

    while highest <= lowest:
        print("⚠️ Highest must be greater than lowest.")
        highest = get_int_input("Enter the highest number: ")

    # Generate number and attempts
    correct_number = random.randint(lowest, highest)
    limit_attempts = random.randint(5, 10)   # You can fix this if you want
    attempts = 0

    print(f"\nI’ve picked a number between {lowest} and {highest}.")
    print(f"You have {limit_attempts} attempts. Good luck!\n")

    # Game loop
    while attempts < limit_attempts:
        guess = get_int_input(f"Attempt {attempts+1}/{limit_attempts} → Enter your guess: ")
        attempts += 1

        if guess > correct_number:
            print("🔽 Try lower")
        elif guess < correct_number:
            print("🔼 Try higher")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            if best_score is None or attempts < best_score:
                best_score = attempts
                print("🏆 New best score!")
            else:
                print(f"⭐ Your best score so far: {best_score} attempts")
            break
    else:
        print(f"❌ Out of attempts! The correct number was {correct_number}.")

    return best_score

# Main loop
best_score = None
while True:
    best_score = play_game(best_score)
    play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
    if play_again != "y":
        print("👋 Thanks for playing! Your best score was:",
              best_score if best_score else "No wins yet.")
        break
'''
#version 2
'''
import random
def get_int_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("❌ Invalid input. Please enter a number.")


lowest = int(get_int_input("Enter the lowest number: "))
highest = int(get_int_input("Enter the highest number: "))
correct_number = random.randint(lowest,highest)
count = 0
limit_attempt = random.randint(1,10)
while True:
     
        attempted_number = int(get_int_input(f"Guess the number between {lowest} and {highest}: "))
        if (count <= limit_attempt):
            if(attempted_number > correct_number):
                print("Try lower")
                count += 1
            elif(attempted_number < correct_number):
                print("Try higher")
                count += 1
            elif(attempted_number == correct_number):
                print("Congratulation you're correct!")
                break
        else:
            print("You are running out of attempts. Please try again")
            break
'''
    
#version 1 
'''
correct_number = random.randint(1,100)
while True:
    try:
        attempted_number = int(input("Guess the number between 1 and 100: "))
        if(attempted_number > correct_number):
            print("Try lower")
        elif(attempted_number < correct_number):
            print("Try higher")
        else:
            print("Congratulation you're correct!")
            break
    except ValueError:
        print("Please enter a valid number")
'''
