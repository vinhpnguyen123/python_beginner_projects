import random

valid_choices = ('rock', 'paper', 'scissors')
library = {'rock': '🪨', 'paper': '📄', 'scissors': '✂️'}
win = 0
lose = 0
tie = 0

number_of_rounds = 3
print("Welcome to Rock, Paper, Scissors!")
print(f"You have {number_of_rounds} rounds!")

game_mode = input("Do you want to play a two players game? (yes/no): ").strip().lower()
if game_mode == "yes":
    user_1_name = input("Enter User 1 name: ")
    user_2_name = input("Enter User 2 name: ")
    while True:
        user_1_choice = input(f"Enter your choice {user_1_name} (rock, paper, scissors): ").strip().lower()
        user_2_choice = input(f"Enter your choice {user_2_name} (rock, paper, scissors): ").strip().lower()
        print(f"You guys have {number_of_rounds} rounds!")
        if user_1_choice not in valid_choices and user_2_choice not in valid_choices:
            print("Invalid choice. Please choose rock, paper, or scissors.")
            continue
        print(f"{user_1_name} chose: {library[user_1_choice]}")
        print(f"{user_2_name} chose: {library[user_2_choice]}")
        if user_1_choice == user_2_choice:
            print("It's a tie!")
            tie += 1
        elif (user_2_choice == 'rock' and user_1_choice == 'scissors') or \
                (user_2_choice == 'paper' and user_1_choice == 'rock') or \
                (user_2_choice == 'scissors' and user_1_choice == 'paper'):
                print(f"{user_1_name} wins!")
                win += 1
        else:
                print(f"{user_1_name} loses!")   
                lose += 1
        number_of_rounds -= 1
        print(f"Score -> {user_1_name}: {win}, {user_2_name}: {lose}, Ties: {tie}")
        if number_of_rounds == 0:
            print("Game over!")
            if(win > lose):
                print("You are the overall winner!")
            elif(lose > win):
                print("Computer is the overall winner!")
            else:
                print("The game is a tie overall!")
            break

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            break
        
else:
    while True:
        user_choice = input("Enter your choice (rock, paper, scissors): ").strip().lower()
        print(f"You have {number_of_rounds} rounds!")
        if user_choice not in valid_choices:
            print("Invalid choice. Please choose rock, paper, or scissors.")
            continue
        computer_choice = random.choice(valid_choices)
        print(f"You chose: {library[user_choice]}")
        print(f"Computer chose: {library[computer_choice]}")
        if user_choice == computer_choice:
            print("It's a tie!")
            tie += 1
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
                (user_choice == 'paper' and computer_choice == 'rock') or \
                    (user_choice == 'scissors' and computer_choice == 'paper'):
                print("You win!")
                win += 1
        else:
                print("Computer wins!")   
                lose += 1
        number_of_rounds -= 1
        print(f"Score -> You: {win}, Computer: {lose}, Ties: {tie}")
        if number_of_rounds == 0:
            print("Game over!")
            if(win > lose):
                print("You are the overall winner!")
            elif(lose > win):
                print("Computer is the overall winner!")
            else:
                print("The game is a tie overall!")
            break

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            break
        
