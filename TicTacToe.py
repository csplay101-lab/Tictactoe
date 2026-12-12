# Tic-tac-toe for two players

# Each winning line is three board positions (0 to 8) that win together.
WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]


def show_board(board):
    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])


def get_move(board, player):
    while True:
        choice = input("Player " + player + ", pick a square (1-9): ")
        if choice.isdigit() and 1 <= int(choice) <= 9:
            position = int(choice) - 1      # the board list starts at 0
            if board[position] == " ":
                return position             # leaves the function with the answer
            print("That square is taken. Try again.")
        else:
            print("Please type a number from 1 to 9.")


def has_won(board, player):
    for a, b, c in WINNING_LINES:
        if board[a] == player and board[b] == player and board[c] == player:
            return True
    return False


def is_full(board):
    return " " not in board


# ----- Main game -----
board = [" "] * 9
current_player = "X"

print("Welcome to Tic-tac-toe!")
print("Squares are numbered like this:")
print("1 | 2 | 3")
print("4 | 5 | 6")
print("7 | 8 | 9")

while True:
    show_board(board)
    position = get_move(board, current_player)
    board[position] = current_player

    if has_won(board, current_player):
        show_board(board)
        print("Player", current_player, "wins!")
        break

    if is_full(board):
        show_board(board)
        print("It's a draw!")
        break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"
