def show_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_win(board, player):
    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


def play_game():
    board = [" "] * 9
    player = "X"

    print("Welcome to Tic-Tac-Toe!")
    show_board(list(range(1, 10)))

    while True:
        choice = input(f"Player {player}, choose a position (1-9): ")

        if choice not in "123456789" or len(choice) != 1:
            print("Invalid input. Try again.")
            continue

        position = int(choice) - 1

        if board[position] != " ":
            print("Position is already taken. Try again.")
            continue

        board[position] = player

        show_board(board)

        if check_win(board, player):
            print(f"Player {player} wins!")
            break

        if " " not in board:
            print("It's a draw!")
            break

        if player == "X":
            player = "O"
        else:
            player = "X"


play_game()