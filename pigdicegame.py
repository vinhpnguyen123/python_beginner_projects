import random

def pig_dice_game():
    print("Welcome to the Pig Dice Game!")
    print("Rules:")
    print("1. Players take turns to roll a die.")
    print("2. On your turn, you can roll the die as many times as you want.")
    print("3. Each roll adds to your turn total, but if you roll a 1, your turn ends and you score nothing for that turn.")
    print("4. You can choose to 'hold' and add your turn total to your overall score.")
    print("5. The first player to reach 100 points wins!\n")

    player_scores = [0, 0]
    current_player = 0

    