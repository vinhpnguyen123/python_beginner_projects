'''
board = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"]
]
RED = "\033[91m"
BLUE = "\033[94m"
RESET = "\033[0m"
def print_board():
    for row in board:
        row_str = []
        for cell in row:
            if cell == "X":
                row_str.append(RED + cell + RESET)
            elif cell == "O":
                row_str.append(BLUE + cell + RESET)
            else:
                row_str.append(cell)
        print(" | ".join(row_str))
        print("-" * 9)  
def check_winner(player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3)):
        return True
    return False
def is_draw():
    return all(cell in ['X', 'O'] for row in board for cell in row)



print("Welcome to Tic-Tac-Toe!")
print_board()
current_player = "X"
while True:
    move = input(f"Player {current_player}, enter your move (1-9): ")
    if move not in [str(i) for i in range(1, 10)]:
        print("Invalid move. Please try again.")
        continue
    # row, col = divmod(int(move) - 1, 3)
    # if board[row][col] in ['X', 'O']:
    #     print("Cell already taken. Please try again.")
    #     continue
    # board[row][col] = current_player
    placed = False
    for i in range(3):
            for j in range(3):
                if board[i][j] == move:
                    board[i][j] = current_player
                    placed = True
    if not placed:
            print("❌ Cell already taken. Try again.")
            input("Press Enter to continue...")
            continue

    print_board()
    if check_winner(current_player):
        print(f"Player {current_player} wins!")
        break
    if is_draw():
        print("It's a draw!")
        break
    current_player = "O" if current_player == "X" else "X"

board = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"]
]
# ANSI escape codes for colors
RED = "\033[91m"
BLUE = "\033[94m"
RESET = "\033[0m"

def print_board():
    for row in board:
        row_str = []
        for cell in row:
            if cell == "X":
                row_str.append(RED + "X" + RESET)
            elif cell == "O":
                 row_str.append(BLUE + "X" + RESET)
            else:
                row_str.append(cell)
            print("|".join(row_str))
            print("-" * 9)
            
def check_winner(player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][j] == player for i in range(3)) or all(board[i][j-2] == player for i in range(3)):
        return True
    return False

def is_draw():
    return all(cell in ['X', 'O'] for row in board for cell in row)

print("Welcome to Tic Tac Toe!")
print_board()
current_player = "X"

while True:
    user_choice = input("Enter your choice(1-9): ").strip()
    valid_choices = [str[i] for i in range (1,10)]
    
    if user_choice not in valid_choices:
        print("Please enter a valid choice")
        continue
    
    placed = False
    for i in range(3):
        for j in range(3):
            if board[i][j] == user_choice:
                board[i][j] = current_player
                placed = True
    if not placed:
        print("The place is already taken, please try again")
        continue
    
    print_board()
    if check_winner(current_player):
        print(f"{current_player} wins")
        break
    if is_draw():
        print("That is a tie")
        break
    current_player = "O" if current_player == "X" else "X"
'''
###
def create_board_4():
    return [
        ["1", "2", "3","4"],
        ["5", "6", "7", "8"],
        ["9", "10", "11", "12"],
        ["13","14","15","16"]
    ]

def check_winner_4(board,player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(4):
        if all(board[row][col] == player for row in range(4)):
            return True
    if all(board[i][i] == player for i in range(4)) or all(board[i][3-i] == player for i in range(4)):
        return True
    return False

def is_draw(board):
    return all(cell in ['X', 'O'] for row in board for cell in row)

def play_game_4():
    global score
    board = create_board_4()
    print("Welcome to Tic Tac Toe!")
    print_board(board)
    current_player = "X"
    score = 0
    while True:
        user_choice = input("Enter your choice(1-12): ").strip()
        valid_choices = [str(i) for i in range (1,13)]
        
        if user_choice not in valid_choices:
            print("Please enter a valid choice")
            continue
        
        placed = False
        for i in range(4):
            for j in range(4):
                if board[i][j] == user_choice:
                    board[i][j] = current_player
                    placed = True
        if not placed:
            print("The place is already taken, please try again")
            continue
        
        print_board(board)
        if check_winner_4(board, current_player):
            print(f"{current_player} wins")
            score += 1
            break
        if is_draw(board):
            print("That is a tie")
            break
        current_player = "O" if current_player == "X" else "X"
###
        
def create_board():
    return [
        ["1", "2", "3"],
        ["4", "5", "6"],
        ["7", "8", "9"]
    ]
RED = "\033[91m"
BLUE = "\033[94m"
RESET = "\033[0m"

def print_board(board):
    for row in board:
        row_str = []
        for cell in row:
            if cell == "X":
                row_str.append(RED + "X" + RESET)
            elif cell == "O":
                 row_str.append(BLUE + "O" + RESET)
            else:
                row_str.append(cell)
        print("|".join(row_str))
        print("-" * 9)   
 
 
def check_winner(board,player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def is_draw(board):
    return all(cell in ['X', 'O'] for row in board for cell in row)

def play_game():
    global score
    board = create_board()
    print("Welcome to Tic Tac Toe!")
    print_board(board)
    current_player = "X"
    score = 0
    while True:
        user_choice = input("Enter your choice(1-9): ").strip()
        valid_choices = [str(i) for i in range (1,10)]
        
        if user_choice not in valid_choices:
            print("Please enter a valid choice")
            continue
        
        placed = False
        for i in range(3):
            for j in range(3):
                if board[i][j] == user_choice:
                    board[i][j] = current_player
                    placed = True
        if not placed:
            print("The place is already taken, please try again")
            continue
        
        print_board(board)
        if check_winner(board, current_player):
            print(f"{current_player} wins")
            score += 1
            break
        if is_draw(board):
            print("That is a tie")
            break
        current_player = "O" if current_player == "X" else "X"

while True:
    mode = input("Please choose the board sizes(3x3;4x4): ").strip().lower()
    if mode == "3x3":
        play_game()
    elif mode == "4x4":
        play_game_4()
    else:
        print("Please enter a valid board sizes")
        continue
    print(score)
    play_again = input("Do you want to play again(y/n): ").strip().capitalize()
    if play_again != "Y":
        print("Thanks for playing!")
        break    