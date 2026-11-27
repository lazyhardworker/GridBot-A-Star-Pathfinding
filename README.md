# GridBot: A* Pathfinding Visualization

A software simulation of A* pathfinding on a 2D grid, built in Python with Pygame. A virtual robot computes a route from a start cell to a goal cell around obstacles, animates the search, and then drives along the path.

Developed for the Kathmandu University Robotics Club (KURC) selection assignment, Track 07: Algorithms, Path Planning & Computational Modelling.

## Features

- A* search with a Manhattan-distance heuristic and a priority queue
- Four-directional movement with uniform cost (one move per cell)
- Animated exploration, final path highlighting, and a virtual robot that follows the route
- Four predefined test environments: open grid, single barrier, maze, blocked grid
- Click to place or remove obstacles and build custom layouts
- On-screen readout of path length, explored cells, execution time, active test, and status
- Correctly reports when no path exists

## Scope

GridBot is a software simulation only. It does not use a physical robot, sensors, a camera, a motor controller, Bluetooth, or live mapping. Movement is a sequence of steps between adjacent grid cells.

## Requirements

- Python 3.11 (developed on 3.11.9)
- Pygame 2.6.1
- Tested on Windows 11

## Installation and Running

```bash
pip install pygame==2.6.1
python main.py
```

## Controls

| Input       | Function                              |
|-------------|---------------------------------------|
| `1`         | Load the open-grid template           |
| `2`         | Load the single-barrier template      |
| `3`         | Load the maze template                |
| `4`         | Load the blocked-grid template        |
| `R`         | Reset the grid and clear results      |
| `SPACE`     | Run A* on the current grid            |
| Mouse click | Toggle an obstacle in a grid cell     |

## Project Structure

| File            | Contents                                                                   |
|-----------------|----------------------------------------------------------------------------|
| `main.py`       | Pygame interface, event handling, visualization, test templates, dashboard, robot animation |
| `algorithms.py` | A* search, heuristic calculation, neighbour generation                      |

## How It Works

**Grid.** The environment is a 24 × 32 grid of 25-pixel cells (800 × 600 window). A cell is `0` (free) or `1` (obstacle), addressed as `(row, column)`. The start is `(2, 2)` and the goal is `(21, 29)`.

**Search.** Each candidate cell is scored with

```
f(n) = g(n) + h(n)
h(n) = |r_n - r_goal| + |c_n - c_goal|
```

where `g(n)` is the number of moves from the start. With four-directional unit-cost movement, Manhattan distance never overestimates the remaining cost, so it is admissible. The search keeps an open priority queue, a `came_from` map for path reconstruction, a `g_score` map, and an explored collection. When the goal is reached, the path is rebuilt by following parent links back to the start. If the queue empties first, no path exists.

**Timing.** Execution time is measured around the A* call with `time.perf_counter()`. It excludes the exploration animation and the robot movement.

## Test Results

Single-run observations on the development machine:

| Environment    | Path length (moves) | Explored cells | Time (ms) |
|----------------|---------------------|----------------|-----------|
| Open Grid      | 46                  | 560            | 4.875     |
| Single Barrier | 46                  | 280            | 1.728     |
| Maze           | 88                  | 565            | 4.520     |
| Blocked Grid   | No path             | 320            | 1.675     |

The open-grid path of 46 moves equals the Manhattan distance between start and goal, which is the lower bound for this movement model. The blocked grid confirms the failure case: the search terminates and reports that no path exists.

Timings are single runs, not averaged benchmarks, and will vary with system load.

## Limitations

- Assumes a known, static grid
- No sensor uncertainty, moving obstacles, physical dimensions, wheel dynamics, or localization error
- Four-directional movement with uniform costs only
- Timings come from individual runs, and there is no quantitative comparison against other algorithms yet

## Future Work

- Compare A* with Dijkstra's algorithm and breadth-first search on identical maps
- Run repeated trials and report mean execution time and variation
- Add weighted terrain with different traversal costs
- Add diagonal movement with a suitable heuristic
- Handle dynamic obstacles with re-planning
- Extend toward sensor-based mapping and, as a separate project, physical robot integration

## Reference

P. E. Hart, N. J. Nilsson, and B. Raphael, "A Formal Basis for the Heuristic Determination of Minimum Cost Paths," *IEEE Transactions on Systems Science and Cybernetics*, vol. 4, no. 2, pp. 100-107, 1968. doi: 10.1109/TSSC.1968.300136

## Author

Ashutosh Chaudhary, Computer Science, Kathmandu University