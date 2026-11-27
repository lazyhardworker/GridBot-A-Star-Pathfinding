
import pygame

pygame.init()

# Window settings
WIDTH = 800
HEIGHT = 600
CELL_SIZE = 25

ROWS = HEIGHT // CELL_SIZE
COLS = WIDTH // CELL_SIZE

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GridBot - A* Pathfinding")

# Colors (RGB)
BACKGROUND = (30, 30, 30)
GRID_COLOR = (70, 70, 70)
EMPTY_COLOR = (220, 220, 220)
START_COLOR = (50, 200, 80)
GOAL_COLOR = (220, 60, 60)
OBSTACLE_COLOR = (40, 40, 40)

# Grid data
grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

# Starting and ending positions (row, column)
start = (2, 2)
goal = (21, 29)

running = True

while running:

  for event in pygame.event.get():

    if event.type == pygame.QUIT:
        running = False

    # Handle mouse clicks
    if event.type == pygame.MOUSEBUTTONDOWN:

        mouse_x, mouse_y = pygame.mouse.get_pos()

        col = mouse_x // CELL_SIZE
        row = mouse_y // CELL_SIZE

        # Prevent modifying start and goal
        if (row, col) != start and (row, col) != goal:

            # Toggle obstacle
            grid[row][col] = 1 - grid[row][col]
    screen.fill(BACKGROUND)

    # Draw every grid cell
    for row in range(ROWS):
        for col in range(COLS):

            rect = pygame.Rect(
                col * CELL_SIZE,
                row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            color = EMPTY_COLOR

            if grid[row][col] == 1:
                color = OBSTACLE_COLOR

            if (row, col) == start:
                color = START_COLOR

            elif (row, col) == goal:
                color = GOAL_COLOR

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, GRID_COLOR, rect, 1)

    pygame.display.flip()

pygame.quit()
