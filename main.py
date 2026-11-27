
import pygame
import time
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
ROBOT_COLOR = (30, 100, 255)

# Text display
font = pygame.font.SysFont("Arial", 20)
small_font = pygame.font.SysFont("Arial", 15)
TEXT_COLOR = (0, 0, 0)

# Grid data
grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

# Start and goal positions
start = (2, 2)
goal = (21, 29)

# Dashboard information
current_template = "Open Grid"
simulation_status = "READY"

# Pathfinding results
path = None
explored = []
show_exploration = False
execution_time = None

# Animation settings
clock = pygame.time.Clock()
search_start_time = 0
exploration_speed = 20
robot_start_delay = 1000

# Robot movement settings
robot_position = start
robot_index = 0
robot_speed = 120
last_move_time = 0


def load_template(template_number):

    global grid, path, explored
    global show_exploration, robot_position
    global robot_index, last_move_time
    global execution_time, current_template
    global simulation_status

    # Start with an empty grid
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

    template_names = {
        1: "Open Grid",
        2: "Single Barrier",
        3: "Maze",
        4: "Blocked Grid"
    }

    current_template = template_names[template_number]

    if template_number == 2:
        # Single barrier with one opening
        for col in range(COLS):
            if col != 25:
                grid[10][col] = 1

    elif template_number == 3:
        # Maze with alternating openings
        for col in range(COLS):
            if col != 5:
                grid[6][col] = 1

            if col != 26:
                grid[12][col] = 1

            if col != 5:
                grid[18][col] = 1

    elif template_number == 4:
        # Completely blocked route
        for col in range(COLS):
            grid[10][col] = 1

    # Clear previous simulation results
    path = None
    explored = []
    show_exploration = False
    robot_position = start
    robot_index = 0
    last_move_time = 0
    execution_time = None
    simulation_status = "READY"

    print(f"Loaded test template: {current_template}")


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

            if 0 <= row < ROWS and 0 <= col < COLS:

                if (row, col) != start and (row, col) != goal:

                    grid[row][col] = 1 - grid[row][col]

                    # Clear previous search results
                    path = None
                    explored = []
                    show_exploration = False
                    execution_time = None
                    robot_position = start
                    robot_index = 0

                    current_template = "Custom Map"
                    simulation_status = "READY"

        # Keyboard input
        if event.type == pygame.KEYDOWN:

            # Load test templates
            if event.key == pygame.K_1:
                load_template(1)

            elif event.key == pygame.K_2:
                load_template(2)

            elif event.key == pygame.K_3:
                load_template(3)

            elif event.key == pygame.K_4:
                load_template(4)

            # Reset grid
            elif event.key == pygame.K_r:

                grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

                path = None
                explored = []
                show_exploration = False
                execution_time = None

                robot_position = start
                robot_index = 0
                last_move_time = 0

                current_template = "Custom / Reset"
                simulation_status = "READY"

            # Run A* algorithm
            elif event.key == pygame.K_SPACE:

                start_time = time.perf_counter()

                path, explored = astar(grid, start, goal)

                end_time = time.perf_counter()

                execution_time = (end_time - start_time) * 1000

                show_exploration = True
                search_start_time = pygame.time.get_ticks()

                robot_position = start
                robot_index = 0
                last_move_time = 0

                if path:
                    simulation_status = "SEARCHING"

                    print("\nPath found:", path)
                    print("Path length:", len(path) - 1)
                    print("Explored cells:", len(explored))
                    print(f"Execution time: {execution_time:.3f} ms")

                else:
                    simulation_status = "NO PATH"
                    print("\nNo path found!")

    # Calculate animation progress
    visible_count = 0
    elapsed_time = 0

    if show_exploration:

        elapsed_time = pygame.time.get_ticks() - search_start_time

        visible_count = min(
            len(explored),
            elapsed_time // exploration_speed
        )

    visible_explored = set(explored[:visible_count])

    # Move robot after exploration finishes
    if path and show_exploration:

        if (
            visible_count >= len(explored)
            and elapsed_time >= (
                len(explored) * exploration_speed + robot_start_delay
            )
        ):

            current_time = pygame.time.get_ticks()

            if current_time - last_move_time >= robot_speed:

                if robot_index < len(path) - 1:

                    robot_index += 1
                    robot_position = path[robot_index]

                    simulation_status = "MOVING"

                    if robot_position == goal:
                        simulation_status = "ARRIVED"

                else:
                    simulation_status = "ARRIVED"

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
                color = ROBOT_COLOR

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, GRID_COLOR, rect, 1)

    # Dashboard display
    if show_exploration:

        if path:
            info_text = (
                f"Path: {len(path) - 1} | "
                f"Explored: {len(explored)} | "
                f"Time: {execution_time:.3f} ms"
            )
        else:
            info_text = (
                f"No path found! | "
                f"Explored: {len(explored)} | "
                f"Time: {execution_time:.3f} ms"
            )

        text_surface = font.render(
            info_text,
            True,
            TEXT_COLOR
        )

        screen.blit(text_surface, (10, 10))

    template_surface = font.render(
        f"Test: {current_template}",
        True,
        TEXT_COLOR
    )

    screen.blit(template_surface, (10, 35))

    status_surface = font.render(
        f"Status: {simulation_status}",
        True,
        TEXT_COLOR
    )

    screen.blit(status_surface, (10, 60))

    controls_surface = small_font.render(
        "1-4: Templates | R: Reset | SPACE: Run | Mouse: Obstacles",
        True,
        TEXT_COLOR
    )

    screen.blit(controls_surface, (10, 85))

    # Update display
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
