# Simple 2-player Tic Tac Toe

board = [" " for _ in range(9)]

def print_board():
    print("\n")
    for i in range(3):
        print(board[i*3] + " | " + board[i*3+1] + " | " + board[i*3+2])
        if i < 2:
            print("--+---+--")
    print("\n")

def check_winner(player):
    win_pos = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for pos in win_pos:
        if all(board[i] == player for i in pos):
            return True
    return False

def tic_tac_toe():
    current_player = "X"
    for turn in range(9):
        print_board()
        move = int(input(f"Player {current_player}, choose (0-8): "))
        if board[move] != " ":
            print("Spot taken! Try again.")
            continue
        board[move] = current_player
        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            return
        current_player = "O" if current_player == "X" else "X"
    print_board()
    print("It's a draw!")

# Start the game
tic_tac_toe()
