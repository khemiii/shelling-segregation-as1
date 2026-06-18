import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

# -----------------------------
# Make randomness reproducible
# -----------------------------
np.random.seed(42)

# -----------------------------
# 1. Define parameters
# -----------------------------
size = 30                    # Grid size: 30 x 30
empty_ratio = 0.15           # Fraction of empty cells
threshold_red = 0.3          # Minimum proportion of similar neighbors for red agents
threshold_blue = 0.5         # Minimum proportion of similar neighbors for blue agents
max_rounds = 20              # Maximum number of simulation rounds

# Encoding:
# 0 = empty
# 1 = red
# 2 = blue

# -----------------------------
# 2. Create random grid
# -----------------------------
# Probabilities for empty, red, and blue cells
probabilities = [
    empty_ratio,
    (1 - empty_ratio) / 2,
    (1 - empty_ratio) / 2
]

# Generate random grid
grid = np.random.choice(
    [0, 1, 2],
    size=(size, size),
    p=probabilities
)

# -----------------------------
# 3. Helper function:
#    Find neighbors of a cell
# -----------------------------
def get_neighbors(grid, x, y):
    """Returns all non-empty neighbors of a cell."""

    neighbor_list = []

    rows, cols = grid.shape

    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:

            # Skip the cell itself
            if dx == 0 and dy == 0:
                continue

            nx, ny = x + dx, y + dy

            # Check whether neighbor lies inside the grid
            if 0 <= nx < rows and 0 <= ny < cols:
                if grid[nx, ny] != 0:
                    neighbor_list.append(grid[nx, ny])

    return neighbor_list

# -----------------------------
# 4. Check whether an agent is satisfied
# -----------------------------
def is_satisfied(grid, x, y, threshold_red, threshold_blue):
    """Checks whether an agent has enough similar neighbors."""

    agent = grid[x, y]

    # Empty cells are not agents
    if agent == 0:
        return True

    neighborhood = get_neighbors(grid, x, y)

    # If there are no neighbors, the agent is considered satisfied
    if len(neighborhood) == 0:
        return True

    same_type = sum(
        1 for neighbor in neighborhood
        if neighbor == agent
    )

    ratio_same = same_type / len(neighborhood)

    # Different threshold depending on agent color
    if agent == 1:      # red
        return ratio_same >= threshold_red
    else:               # blue
        return ratio_same >= threshold_blue

# -----------------------------
# 5. Compute segregation index
# -----------------------------
def segregation_index(grid):
    """
    Computes the average proportion of same-type neighbors
    over all agents in the grid.
    """

    ratios = []

    for x in range(grid.shape[0]):
        for y in range(grid.shape[1]):

            agent = grid[x, y]

            # Ignore empty cells
            if agent == 0:
                continue

            neighbors = get_neighbors(grid, x, y)

            # Ignore agents without neighbors
            if len(neighbors) == 0:
                continue

            same_neighbors = sum(
                1 for neighbor in neighbors
                if neighbor == agent
            )

            ratio = same_neighbors / len(neighbors)

            ratios.append(ratio)

    return np.mean(ratios)

# -----------------------------
# 6. One simulation round
# -----------------------------
def simulate_round(grid, threshold_red, threshold_blue):
    """Moves all unsatisfied agents to random empty cells."""

    unsatisfied = []
    empty_cells = []

    # Collect all unsatisfied agents and empty cells
    for x in range(grid.shape[0]):
        for y in range(grid.shape[1]):

            if grid[x, y] == 0:
                empty_cells.append((x, y))

            elif not is_satisfied(
                grid,
                x,
                y,
                threshold_red,
                threshold_blue
            ):
                unsatisfied.append((x, y))

    # Stop if no unsatisfied agents or no empty cells exist
    if len(unsatisfied) == 0 or len(empty_cells) == 0:
        return grid, 0

    # Shuffle order to make movement random
    np.random.shuffle(unsatisfied)
    np.random.shuffle(empty_cells)

    moves = min(len(unsatisfied), len(empty_cells))

    # Create a copy of the grid
    new_grid = grid.copy()

    for i in range(moves):

        old_x, old_y = unsatisfied[i]
        new_x, new_y = empty_cells[i]

        # Move agent to new empty cell
        new_grid[new_x, new_y] = new_grid[old_x, old_y]
        new_grid[old_x, old_y] = 0

    return new_grid, moves

# -----------------------------
# 7. Calculate initial segregation
# -----------------------------
initial_segregation = segregation_index(grid)

print(
    f"Initial segregation index: "
    f"{initial_segregation:.3f}"
)

# -----------------------------
# 8. Display initial state
# -----------------------------
colors = ListedColormap(["white", "red", "blue"])

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(grid, cmap=colors, vmin=0, vmax=2)
plt.title("Initial State")
plt.axis("off")

# -----------------------------
# 9. Run simulation
# -----------------------------
current_grid = grid.copy()

for round_num in range(max_rounds):

    current_grid, moves = simulate_round(
        current_grid,
        threshold_red,
        threshold_blue
    )

    # Stop if nobody moves anymore
    if moves == 0:
        print(
            f"Simulation ended after "
            f"{round_num + 1} rounds."
        )
        break

# -----------------------------
# 10. Calculate final segregation
# -----------------------------
final_segregation = segregation_index(current_grid)

print(
    f"Final segregation index: "
    f"{final_segregation:.3f}"
)

print(
    f"Change in segregation: "
    f"{final_segregation - initial_segregation:.3f}"
)

# -----------------------------
# 11. Display final state
# -----------------------------
plt.subplot(1, 2, 2)
plt.imshow(current_grid, cmap=colors, vmin=0, vmax=2)
plt.title("Final State")
plt.axis("off")

plt.tight_layout()
plt.show()

