from copy import deepcopy

# -----------------------------
# Define goal state
# -----------------------------
GOAL_STATE = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 0]]  # 0 represents the blank

# -----------------------------
# Utility Functions
# -----------------------------
def find_blank(state):
    """Find the position (row, col) of the blank (0) tile."""
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def is_goal(state):
    """Check if the given state is the goal."""
    return state == GOAL_STATE

def print_state(state):
    """Pretty-print the puzzle board."""
    for row in state:
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print()

# -----------------------------
# Move Generation
# -----------------------------
def get_neighbors(state):
    """Generate all valid moves (Up, Down, Left, Right)."""
    x, y = find_blank(state)
    directions = {
        'Up': (-1, 0),
        'Down': (1, 0),
        'Left': (0, -1),
        'Right': (0, 1)
    }
    neighbors = []

    for move, (dx, dy) in directions.items():
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = deepcopy(state)
            # Swap blank with target tile
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append((move, new_state))
    return neighbors

# -----------------------------
# Depth-Limited Search (recursive)
# -----------------------------
def DLS(state, depth_limit, path, visited):
    """Recursive depth-limited search."""
    if is_goal(state):
        return path

    if depth_limit == 0:
        return None

    visited.add(tuple(map(tuple, state)))  # convert list→tuple for hashing

    for move, neighbor in get_neighbors(state):
        if tuple(map(tuple, neighbor)) not in visited:
            result = DLS(neighbor, depth_limit - 1, path + [move], visited)
            if result is not None:
                return result
    return None

# -----------------------------
# Iterative Deepening DFS
# -----------------------------
def IDDFS(initial_state, max_depth=20):
    """Perform Iterative Deepening DFS up to a depth limit."""
    for depth in range(max_depth + 1):
        print(f"🔁 Searching with depth limit = {depth}")
        visited = set()
        result = DLS(initial_state, depth, [], visited)
        if result is not None:
            print(f"✅ Goal found at depth {depth}")
            return result
    print("❌ No solution found within the given depth limit.")
    return None

# -----------------------------
# Main Driver Code
# -----------------------------
if __name__ == "__main__":
    # Define initial configuration
    initial_state = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]

    print("Initial State:")
    print_state(initial_state)
    print("Goal State:")
    print_state(GOAL_STATE)

    # Run IDDFS
    path = IDDFS(initial_state, max_depth=20)

    # Print Result
    if path:
        print("\n🧭 Moves to reach goal:")
        print(" → ".join(path))
        print(f"\nTotal moves: {len(path)}")
    else:
        print("\nNo solution found.")
