
def heuristic(current, goal):
    """
    Calculate Manhattan distance between two grid positions.

    Positions are represented as (row, column).
    """
    row_distance = abs(current[0] - goal[0])
    col_distance = abs(current[1] - goal[1])

    return row_distance + col_distance


def get_neighbors(position, grid):
    row, col = position

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    neighbors = []

    rows = len(grid)
    cols = len(grid[0])

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        # Check grid boundaries
        if 0 <= new_row < rows and 0 <= new_col < cols:

            # Check whether the cell is an obstacle
            if grid[new_row][new_col] == 0:
                neighbors.append((new_row, new_col))

    return neighbors
