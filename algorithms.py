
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


import heapq


def astar(grid, start, goal):
    # Priority queue: (f_score, position)
    open_set = []
    heapq.heappush(open_set, (0, start))

    # Track the previous cell for each visited cell
    came_from = {}

    # Actual cost from start to each cell
    g_score = {start: 0}

    # Estimated total cost
    f_score = {start: heuristic(start, goal)}

    # Track explored cells
    explored = []

    while open_set:

        # Get the cell with the lowest f_score
        current_f, current = heapq.heappop(open_set)

        # Ignore outdated queue entries
        if current in explored:
            continue

        explored.append(current)

        # Destination reached
        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return path, explored

        # Examine neighboring cells
        for neighbor in get_neighbors(current, grid):

            if neighbor in explored:
                continue

            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float("inf")):

                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f = tentative_g + heuristic(neighbor, goal)
                f_score[neighbor] = f

                heapq.heappush(open_set, (f, neighbor))

    # No valid path exists
    return None, explored
