
import pygame
from algorithms import astar

pygame.init()

# Window settings
WIDTH = 800
HEIGHT = 600
CELL_SIZE = 25

ROWS = HEIGHT // CELL_SIZE
COLS = WIDTH // CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GridBot - A* Pathfinding")

# Colors
BACKGROUND = (30, 30, 30)
GRID_COLOR = (70, 70, 70)
EMPTY_COLOR = (220, 220, 220)
START_COLOR = (50, 200, 80)
GOAL_COLOR = (220, 60, 60)
OBSTACLE_COLOR = (40, 40, 40)
EXPLORED_COLOR = (65, 130, 220)
PATH_COLOR = (240, 195, 55)

# Grid data
grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

# Start and goal positions (row, column)
start = (2, 2)
goal = (21, 29)

# Pathfinding results
path = None
explored = []
show_exploration = False

# Animation settings
clock = pygame.time.Clock()
search_start_time = 0
exploration_speed = 20
robot_start_delay = 1000  # Wait 1 second after exploration
# Robot movement settings
robot_position = start
robot_index = 0
robot_speed = 120  # milliseconds per cell
last_move_time = 0
running = True

while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Mouse obstacle placement
        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            col = mouse_x // CELL_SIZE
            row = mouse_y // CELL_SIZE

            if (row, col) != start and (row, col) != goal:

                grid[row][col] = 1 - grid[row][col]

                # Clear previous search results
                path = None
                explored = []
                show_exploration = False

        # Keyboard input
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

                path = None
                explored = []
                show_exploration = False

                robot_position = start
                robot_index = 0
                last_move_time = 0

            if event.key == pygame.K_SPACE:

                path, explored = astar(grid, start, goal)

                show_exploration = True
                search_start_time = pygame.time.get_ticks()
                robot_position = start
                robot_index = 0
                last_move_time = 0

                if path:
                    print("\nPath found:", path)
                    print("Path length:", len(path) - 1)
                    print("Explored cells:", len(explored))
                else:
                    print("\nNo path found!")
   
    # Calculate animation progress
    visible_count = 0

    if show_exploration:
        elapsed_time = (
            pygame.time.get_ticks() - search_start_time
        )

        visible_count = min(
            len(explored),
            elapsed_time // exploration_speed
        )

    visible_explored = set(explored[:visible_count])
    # Move robot after exploration finishes
    if path and show_exploration:

        if (
        visible_count >= len(explored)
        and elapsed_time >= len(explored) * exploration_speed + robot_start_delay
        ):
            if robot_index < len(path):
                current_time = pygame.time.get_ticks()

                if current_time - last_move_time >= robot_speed:
                    robot_position = path[robot_index]
                    robot_index += 1
                    last_move_time = current_time
    # Reveal final path after exploration
    path_set = set()

    if path and visible_count >= len(explored):
        path_set = set(path)

    # Draw background
    screen.fill(BACKGROUND)

    # Draw grid
    for row in range(ROWS):
        for col in range(COLS):

            position = (row, col)

            rect = pygame.Rect(
                col * CELL_SIZE,
                row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            color = EMPTY_COLOR

            if grid[row][col] == 1:
                color = OBSTACLE_COLOR

            if position in visible_explored:
                color = EXPLORED_COLOR

            if position in path_set:
                color = PATH_COLOR

            if position == start:
                color = START_COLOR

            elif position == goal:
                color = GOAL_COLOR
            if position == robot_position:
                color = (30, 100, 255)

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, GRID_COLOR, rect, 1)

    # Update display
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
