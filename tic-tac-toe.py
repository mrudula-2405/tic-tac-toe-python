def display_board(board):
    print("+-------+-------+-------+")
    for row in board:
        print("|       |       |       |")
        print("|   " + row[0] + "   |   " + row[1] + "   |   " + row[2] + "   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    while True:
        move = input("Enter your move: ")

        if not move.isdigit():
            print("Invalid input. Enter a number between 1 and 9.")
            continue

        move = int(move)

        if move < 1 or move > 9:
            print("Number must be between 1 and 9.")
            continue

        row = (move - 1) // 3
        col = (move - 1) % 3

        if board[row][col] in ['X', 'O']:
            print("Field already occupied. Try again.")
            continue

        board[row][col] = 'O'
        break


def make_list_of_free_fields(board):
    free_fields = []

    for row in range(3):
        for col in range(3):
            if board[row][col] not in ['X', 'O']:
                free_fields.append((row, col))

    return free_fields

def victory_for(board, sign):
    for row in board:
        if row[0] == row[1] == row[2] == sign:
            return True
    
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == sign:
            return True
            
    if board[0][0] == board[1][1] == board[2][2] == sign:
        return True

    if board[0][2] == board[1][1] == board[2][0] == sign:
        return True

    return False
    
from random import randrange

def draw_move(board):
    free = make_list_of_free_fields(board)

    if free:
        move = free[randrange(len(free))]
        board[move[0]][move[1]] = 'X'
        
board = [
    ['1', '2', '3'],
    ['4', 'X', '6'],
    ['7', '8', '9']
]

while True:
    display_board(board)

    if victory_for(board, 'X'):
        print("Computer won!")
        break

    if victory_for(board, 'O'):
        print("You won!")
        break

    if not make_list_of_free_fields(board):
        print("It's a tie!")
        break

    enter_move(board)

    if victory_for(board, 'O'):
        display_board(board)
        print("You won!")
        break

    if not make_list_of_free_fields(board):
        display_board(board)
        print("It's a tie!")
        break

    draw_move(board)
