"""
===============================================================
  SUDOKU SOLVER — Constraint Satisfaction Problem (CSP)
                  with Backtracking Search
  AI Problem Solving Assignment
===============================================================
  Algorithm : CSP + Backtracking + Constraint Propagation
  Language  : Python 3
  How to Run: python sudoku.py
===============================================================
"""

import time
import copy

# ─── Sample Puzzles ─────────────────────────────────────────
PUZZLES = {
    "Easy": [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ],
    "Moderate": [
        [0, 0, 3, 0, 2, 0, 6, 0, 0],
        [9, 0, 0, 3, 0, 5, 0, 0, 1],
        [0, 0, 1, 8, 0, 6, 4, 0, 0],
        [0, 0, 8, 1, 0, 2, 9, 0, 0],
        [7, 0, 0, 0, 0, 0, 0, 0, 8],
        [0, 0, 6, 7, 0, 8, 2, 0, 0],
        [0, 0, 2, 6, 0, 9, 5, 0, 0],
        [8, 0, 0, 2, 0, 3, 0, 0, 9],
        [0, 0, 5, 0, 1, 0, 3, 0, 0],
    ],
}

# ─── Display ────────────────────────────────────────────────
def print_grid(grid, title=""):
    if title:
        print(f"\n{'─'*29}")
        print(f"  {title}")
        print(f"{'─'*29}")
    print()
    for r, row in enumerate(grid):
        if r in (3, 6):
            print("  ───────┼───────┼───────")
        line = "  "
        for c, val in enumerate(row):
            if c in (3, 6):
                line += "│ "
            line += (str(val) if val else '·') + ' '
        print(line)
    print()

# ─── CSP Constraints ────────────────────────────────────────
def is_valid(grid, row, col, num):
    """
    Check if placing 'num' at grid[row][col] satisfies all constraints:
      1. Row constraint    — num not in this row
      2. Column constraint — num not in this column
      3. Box constraint    — num not in the 3×3 box
    """
    # Row constraint
    if num in grid[row]:
        return False

    # Column constraint
    if num in [grid[r][col] for r in range(9)]:
        return False

    # 3×3 Box constraint
    box_r = (row // 3) * 3
    box_c = (col // 3) * 3
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if grid[r][c] == num:
                return False

    return True

def get_possible_values(grid, row, col):
    """Returns set of valid values for an empty cell (domain)."""
    used = set(grid[row])                          # row values
    used |= {grid[r][col] for r in range(9)}       # column values
    br, bc = (row//3)*3, (col//3)*3
    used |= {grid[r][c]                            # box values
             for r in range(br, br+3)
             for c in range(bc, bc+3)}
    return set(range(1, 10)) - used

def find_most_constrained_cell(grid):
    """
    MRV Heuristic (Minimum Remaining Values):
    Choose the empty cell with the fewest legal values.
    This reduces branching factor significantly.
    """
    min_vals = 10
    best = None
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                possible = get_possible_values(grid, r, c)
                if len(possible) < min_vals:
                    min_vals = len(possible)
                    best = (r, c, possible)
                    if min_vals == 1:   # Can't do better
                        return best
    return best

# ─── Backtracking Solver ────────────────────────────────────
stats = {"backtracks": 0, "calls": 0}

def solve(grid):
    """
    CSP Backtracking Solver with MRV heuristic.
    
    Returns:
        True if solved (grid modified in place), False otherwise.
    """
    stats["calls"] += 1
    cell = find_most_constrained_cell(grid)

    if cell is None:
        return True   # All cells filled — solved!

    row, col, possible = cell

    for num in possible:
        if is_valid(grid, row, col, num):
            grid[row][col] = num          # Try this value

            if solve(grid):
                return True               # Recurse — success!

            grid[row][col] = 0            # Backtrack
            stats["backtracks"] += 1

    return False   # Trigger backtrack in caller

# ─── Validate Solution ──────────────────────────────────────
def validate_solution(grid):
    """Verify the solved grid satisfies all Sudoku constraints."""
    target = set(range(1, 10))

    # Check rows
    for row in grid:
        if set(row) != target:
            return False

    # Check columns
    for col in range(9):
        if {grid[r][col] for r in range(9)} != target:
            return False

    # Check 3×3 boxes
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            box = {grid[r][c] for r in range(br, br+3) for c in range(bc, bc+3)}
            if box != target:
                return False

    return True

# ─── Main Demo ──────────────────────────────────────────────
def main():
    print("\n" + "=" * 45)
    print("   SUDOKU SOLVER — CSP Backtracking Search")
    print("   AI Problem Solving Assignment")
    print("=" * 45)

    for name, puzzle in PUZZLES.items():
        grid = copy.deepcopy(puzzle)   # Keep original intact
        stats["backtracks"] = 0
        stats["calls"] = 0

        print_grid(grid, f"PUZZLE: {name}")

        print(f"  Solving with CSP Backtracking...")
        t_start = time.perf_counter()
        success = solve(grid)
        t_end   = time.perf_counter()
        elapsed = (t_end - t_start) * 1000

        if success:
            print_grid(grid, f"SOLUTION: {name}")
            valid = validate_solution(grid)
            print(f"  ✅ Solved in {elapsed:.3f} ms")
            print(f"  📊 Recursive calls : {stats['calls']}")
            print(f"  🔄 Backtracks      : {stats['backtracks']}")
            print(f"  ✔  Solution valid  : {valid}\n")
        else:
            print(f"  ❌ No solution found for {name} puzzle.\n")

# ─── Entry Point ────────────────────────────────────────────
if __name__ == "__main__":
    main()
