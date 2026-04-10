# Tic Tac Toe Game

## Description
A simple terminal-based implementation of the classic Tic Tac Toe game.

## Usage
1. Run the script in a terminal.
2. Follow the on-screen instructions to play the game.

## Code

import random

def print_board(board):
    print('\n')
    for row in board:
        print(' | '.join(row))
        print('---------')

def check_winner(board):
    # Check rows, columns and diagonals for a win
    for row in board:
        if row[0] == row[1] == row[2] != ' ':  
            return row[0]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != ' ':
            return board[0][col]
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]
    return None


def is_board_full(board):
    for row in board:
        if ' ' in row:
            return False
    return True


def tic_tac_toe():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    current_player = 'X'

    while True:
        print_board(board)
        valid_move = False
        while not valid_move:
            try:
                move = int(input(f'Player {current_player}, enter your move (1-9): ')) - 1
                if board[move // 3][move % 3] == ' ':
                    board[move // 3][move % 3] = current_player
                    valid_move = True
                else:
                    print('Invalid move! Try again.')
            except (ValueError, IndexError):
                print('Invalid input! Please enter a number between 1 and 9.')

        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f'Player {winner} wins!')
            break
        if is_board_full(board):
            print_board(board)
            print("It's a draw!")
            break
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == '__main__':
    tic_tac_toe()