# 🤖 AI Problem Solving Assignment
### Tic-Tac-Toe AI + Sudoku Solver (CSP)

---

## 👥 Team Information

| Field | Details |
|-------|---------|
| **Subject** | Artificial Intelligence |
| **Assignment** | Problem Solving with AI Techniques |
| **Problems Selected** | Tic-Tac-Toe AI · Sudoku CSP Solver |
| **Language** | Python 3 · HTML / CSS / JavaScript |

---

## 📁 Repository Structure

```
AI_ProblemSolving_<RegisterNumber>/
│
├── index.html               ← Interactive Website (both games)
│
├── TicTacToe/
│   └── tictactoe.py         ← Python CLI implementation
│
├── SudokuSolver/
│   └── sudoku.py            ← Python CLI implementation
│
└── README.md
```

---

## 🎮 Problem 1 — Tic-Tac-Toe AI (Interactive Game AI)

### Problem Description
Implement an unbeatable AI agent that plays Tic-Tac-Toe against a human player. The AI should choose the optimal move at every step using adversarial search.

### Algorithm Used
**Minimax Algorithm with Alpha-Beta Pruning**

| Concept | Description |
|--------|-------------|
| **Minimax** | Explores all possible future game states recursively |
| **Maximizer** | AI tries to maximise its score |
| **Minimizer** | Human tries to minimise AI's score |
| **Alpha-Beta Pruning** | Skips branches that cannot affect the final result |
| **Scoring** | +10 for AI win, −10 for human win, 0 for draw |

#### How Minimax Works
```
Game State Tree (AI = O, depth = 0):
         [ ][ ][ ][ ][ ][ ][ ][ ][ ]   ← current state
        /         |          \
   AI plays 1  AI plays 2  AI plays 3 ...
      /  \         |         / \
  Human  Human   ...      ...  ...
   ...    ...
         ↓
  Evaluate terminal states → backpropagate scores
```

### Execution Steps (Python)
```bash
# Navigate to TicTacToe folder
cd TicTacToe

# Run the game
python tictactoe.py
```

### Sample Output
```
========================================
   TIC-TAC-TOE — AI vs Human
   Algorithm: Minimax + Alpha-Beta
========================================

Do you want to be X (first) or O (second)? [X/O]: X

You are 'X', AI is 'O'
Enter position number (1-9) to make a move.

  1 | 2 | 3
 ───┼───┼───
    |   |  
 ───┼───┼───
    |   |  
 ───┼───┼───
  7 | 8 | 9

Your move (X), enter 1-9: 5
AI (O) is thinking...
AI plays at position 1
...
🤖 AI WINS! Better luck next time.
```

---

## 🔢 Problem 2 — Sudoku Solver (CSP)

### Problem Description
Solve any valid Sudoku puzzle using AI constraint satisfaction techniques. The solver must fill all empty cells so that every row, column, and 3×3 box contains exactly the digits 1–9 with no repetition.

### Algorithm Used
**Constraint Satisfaction Problem (CSP) with Backtracking Search**

| Concept | Description |
|--------|-------------|
| **Variables** | Each of the 81 cells |
| **Domain** | Digits 1–9 for empty cells |
| **Constraints** | No duplicate in row, column, or 3×3 box |
| **Backtracking** | Try a value → recurse → undo if contradiction |
| **MRV Heuristic** | Choose cell with fewest legal values first |

#### How CSP Backtracking Works
```
1. Find an empty cell (using MRV heuristic)
2. Get possible values for that cell (domain)
3. For each possible value:
   a. Check all constraints (row, col, box)
   b. If valid → assign value → recurse
   c. If recursion fails → unassign (BACKTRACK)
4. If no value works → return False (trigger backtrack)
5. If no empty cells remain → SOLVED ✅
```

### Execution Steps (Python)
```bash
# Navigate to SudokuSolver folder
cd SudokuSolver

# Run the solver
python sudoku.py
```

### Sample Output
```
=============================================
   SUDOKU SOLVER — CSP Backtracking Search
   AI Problem Solving Assignment
=============================================

─────────────────────────────
  PUZZLE: Easy
─────────────────────────────

  5 3 · │ · 7 · │ · · ·
  6 · · │ 1 9 5 │ · · ·
  · 9 8 │ · · · │ · 6 ·
  ───────┼───────┼───────
  8 · · │ · 6 · │ · · 3
  4 · · │ 8 · 3 │ · · 1
  7 · · │ · 2 · │ · · 6
  ───────┼───────┼───────
  · 6 · │ · · · │ 2 8 ·
  · · · │ 4 1 9 │ · · 5
  · · · │ · 8 · │ · 7 9

  Solving with CSP Backtracking...

─────────────────────────────
  SOLUTION: Easy
─────────────────────────────

  5 3 4 │ 6 7 8 │ 9 1 2
  6 7 2 │ 1 9 5 │ 3 4 8
  1 9 8 │ 3 4 2 │ 5 6 7
  ───────┼───────┼───────
  8 5 9 │ 7 6 1 │ 4 2 3
  4 2 6 │ 8 5 3 │ 7 9 1
  7 1 3 │ 9 2 4 │ 8 5 6
  ───────┼───────┼───────
  9 6 1 │ 5 3 7 │ 2 8 4
  2 8 7 │ 4 1 9 │ 6 3 5
  3 4 5 │ 2 8 6 │ 1 7 9

  ✅ Solved in 0.842 ms
  📊 Recursive calls : 61
  🔄 Backtracks      : 0
  ✔  Solution valid  : True
```

---

## 🌐 Interactive Website

Open `index.html` in any browser to use the full interactive version:
- **Tic-Tac-Toe** — Play against AI with Easy / Medium / Hard difficulty
- **Sudoku Solver** — Load puzzles and watch the CSP solver animate step-by-step

---

## 🛠️ Technologies Used

| Layer | Technology |
|-------|-----------|
| AI Logic | Python 3 (standard library only) |
| Website | HTML5, CSS3, Vanilla JavaScript |
| Fonts | Google Fonts (Orbitron, Share Tech Mono, Rajdhani) |
| Algorithms | Minimax, Alpha-Beta Pruning, CSP Backtracking, MRV Heuristic |

---

## ▶️ How to Run

### Website (Recommended)
1. Download / clone this repository
2. Open `index.html` in any modern browser (Chrome, Firefox, Edge)
3. No installation required

### Python CLI
```bash
# Tic-Tac-Toe
cd TicTacToe
python tictactoe.py

# Sudoku Solver
cd SudokuSolver
python sudoku.py
```
> Requires Python 3.6 or higher. No third-party packages needed.

---

## 📚 References

- Russell, S. & Norvig, P. — *Artificial Intelligence: A Modern Approach*
- Minimax Algorithm — Chapter 5 (Adversarial Search)
- CSP & Backtracking — Chapter 6 (Constraint Satisfaction Problems)
