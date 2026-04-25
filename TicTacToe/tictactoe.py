"""
===============================================================
  TIC-TAC-TOE AI — Minimax Algorithm with Alpha-Beta Pruning
  AI Problem Solving Assignment
===============================================================
  Algorithm : Minimax with Alpha-Beta Pruning
  Language  : Python 3
  How to Run: python tictactoe.py
===============================================================
"""

import math
import os

# ─── Board Setup ────────────────────────────────────────────
def create_board():
    return [' '] * 9

def print_board(board):
    print("\n  1 | 2 | 3")
    print(" ───┼───┼───")
    print(f"  {board[0]} | {board[1]} | {board[2]}")
    print(" ───┼───┼───")
    print(f"  {board[3]} | {board[4]} | {board[5]}")
    print(" ───┼───┼───")
    print(f"  {board[6]} | {board[7]} | {board[8]}")
    print("  7 | 8 | 9\n")

# ─── Win Conditions ─────────────────────────────────────────
WIN_COMBOS = [
    [0,1,2], [3,4,5], [6,7,8],  # rows
    [0,3,6], [1,4,7], [2,5,8],  # cols
    [0,4,8], [2,4,6]             # diagonals
]

def check_winner(board, player):
    return any(all(board[i] == player for i in combo) for combo in WIN_COMBOS)

def is_draw(board):
    return ' ' not in board and not check_winner(board, 'X') and not check_winner(board, 'O')

def game_over(board):
    return check_winner(board, 'X') or check_winner(board, 'O') or is_draw(board)

def get_empty_cells(board):
    return [i for i, v in enumerate(board) if v == ' ']

# ─── Minimax with Alpha-Beta Pruning ────────────────────────
def minimax(board, depth, is_maximizing, alpha, beta, ai_sym, human_sym):
    """
    Minimax algorithm with Alpha-Beta pruning.
    
    Parameters:
        board          : current board state
        depth          : current depth in game tree
        is_maximizing  : True if AI's turn, False if human's
        alpha          : best score for maximizer (AI)
        beta           : best score for minimizer (human)
        ai_sym         : AI's symbol (X or O)
        human_sym      : Human's symbol
    
    Returns:
        int: score of the board state
    """
    # Terminal states
    if check_winner(board, ai_sym):
        return 10 - depth       # AI wins (prefer faster wins)
    if check_winner(board, human_sym):
        return depth - 10       # Human wins
    if is_draw(board):
        return 0                # Draw

    empty = get_empty_cells(board)

    if is_maximizing:
        best = -math.inf
        for i in empty:
            board[i] = ai_sym
            score = minimax(board, depth+1, False, alpha, beta, ai_sym, human_sym)
            board[i] = ' '
            best = max(best, score)
            alpha = max(alpha, best)
            if beta <= alpha:   # Beta cutoff (prune)
                break
        return best
    else:
        best = math.inf
        for i in empty:
            board[i] = human_sym
            score = minimax(board, depth+1, True, alpha, beta, ai_sym, human_sym)
            board[i] = ' '
            best = min(best, score)
            beta = min(beta, best)
            if beta <= alpha:   # Alpha cutoff (prune)
                break
        return best

def get_best_move(board, ai_sym, human_sym):
    """Returns the best move index for the AI."""
    best_score = -math.inf
    best_move = None

    for i in get_empty_cells(board):
        board[i] = ai_sym
        score = minimax(board, 0, False, -math.inf, math.inf, ai_sym, human_sym)
        board[i] = ' '
        if score > best_score:
            best_score = score
            best_move = i

    return best_move

# ─── Game Loop ──────────────────────────────────────────────
def play():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=" * 40)
    print("   TIC-TAC-TOE — AI vs Human")
    print("   Algorithm: Minimax + Alpha-Beta")
    print("=" * 40)

    # Choose symbol
    while True:
        choice = input("\nDo you want to be X (first) or O (second)? [X/O]: ").upper()
        if choice in ('X', 'O'):
            break
        print("  Please enter X or O.")

    human = choice
    ai    = 'O' if human == 'X' else 'X'
    board = create_board()

    print(f"\nYou are '{human}', AI is '{ai}'")
    print("Enter position number (1-9) to make a move.\n")

    current = 'X'   # X always goes first

    while not game_over(board):
        print_board(board)

        if current == human:
            while True:
                try:
                    pos = int(input(f"Your move ({human}), enter 1-9: ")) - 1
                    if 0 <= pos <= 8 and board[pos] == ' ':
                        board[pos] = human
                        break
                    else:
                        print("  Invalid move. Try again.")
                except ValueError:
                    print("  Please enter a number 1-9.")
        else:
            print(f"AI ({ai}) is thinking...")
            move = get_best_move(board, ai, human)
            board[move] = ai
            print(f"AI plays at position {move + 1}")

        current = 'O' if current == 'X' else 'X'

    # Result
    print_board(board)
    if check_winner(board, human):
        print("🎉 Congratulations! You WIN!")
    elif check_winner(board, ai):
        print("🤖 AI WINS! Better luck next time.")
    else:
        print("🤝 It's a DRAW!")

    again = input("\nPlay again? [Y/N]: ").upper()
    if again == 'Y':
        play()
    else:
        print("\nThanks for playing! Goodbye.\n")

# ─── Entry Point ────────────────────────────────────────────
if __name__ == "__main__":
    play()
