import random

#ask how many times the users want to roll the dice
roll_times = int(input("How many times do you want to roll the dice: "))
count = 0

for i in range(0,roll_times):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
        
    print(f"({die1}, {die2})")
    count += 1

print(f"You rolled {count} times")


# Roll the dices until the users want to end
'''
while True:
    user_input = input("Roll the dice(y/n):")
    if user_input.lower() == "y":
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        
        print(f"({die1}, {die2})")
    elif user_input.lower() == "n":
        print("Thanks for playing!")
        break
    else:
        print("Invalid input!")
'''
   
