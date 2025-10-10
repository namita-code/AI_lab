import random
import time

def calculate_conflicts(state):
    """Calculate number of pairs of queens attacking each other."""
    conflicts = 0
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            # Same row
            if state[i] == state[j]:
                conflicts += 1
            # Same diagonal
            if abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def get_neighbors(state):
    """Generate all neighbors by moving each queen to a different row in its column."""
    neighbors = []
    n = len(state)
    for col in range(n):
        for row in range(n):
            if row != state[col]:
                neighbor = state.copy()
                neighbor[col] = row
                neighbors.append(neighbor)
    return neighbors

def print_board(state):
    """Print the chessboard."""
    n = len(state)
    for row in range(n):
        line = ""
        for col in range(n):
            if state[col] == row:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()

def hill_climbing(n, max_restarts=100, show_steps=True):
    """Solve n-queens using hill climbing with random restarts, showing the process."""
    for restart in range(max_restarts):
        current = [random.randint(0, n - 1) for _ in range(n)]
        current_conflicts = calculate_conflicts(current)

        if show_steps:
            print(f"\n--- Restart {restart + 1} ---")
            print(f"Initial state: {current} | Conflicts = {current_conflicts}")
            print_board(current)
            time.sleep(0.5)

        while True:
            if current_conflicts == 0:
                if show_steps:
                    print("✅ Solution found!")
                return current

            neighbors = get_neighbors(current)
            neighbor_conflicts = [(calculate_conflicts(nbr), nbr) for nbr in neighbors]
            best_conflict, best_neighbor = min(neighbor_conflicts, key=lambda x: x[0])

            if best_conflict >= current_conflicts:
                if show_steps:
                    print("⚠️ Local maximum reached. Restarting...\n")
                break  # Restart
            else:
                current = best_neighbor
                current_conflicts = best_conflict

                if show_steps:
                    print(f"→ Moved to {current} | Conflicts = {current_conflicts}")
                    print_board(current)
                    time.sleep(0.4)
    return None  # No solution found after max restarts


# Example usage
n = 8
solution = hill_climbing(n, show_steps=True)

if solution:
    print("\n🎯 Final Solution:")
    print_board(solution)
    print("Queen positions (index = column, value = row):")
    for col, row in enumerate(solution):
        print(f"Column {col} → Row {row}")
    print("\nState list:", solution)
else:
    print("No solution found.")
