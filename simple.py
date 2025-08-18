# Simple grid environment
grid = [
    ['S', ' ', ' ', '#', 'G'],
    [' ', '#', ' ', '#', ' '],
    [' ', ' ', ' ', ' ', ' ']
]

# Agent's starting position
agent_pos = [0, 0]

# Get cell content
def get_cell(x, y):
    if 0 <= x < len(grid) and 0 <= y < len(grid[0]):
        return grid[x][y]
    return '#'  # Treat out-of-bounds as wall

# Simple reflex rule: check RIGHT, DOWN, LEFT, UP
def choose_action(x, y, visited):
    directions = {
        'RIGHT': (x, y + 1),
        'DOWN': (x + 1, y),
        'LEFT': (x, y - 1),
        'UP': (x - 1, y)
    }
    for action, (nx, ny) in directions.items():
        if get_cell(nx, ny) != '#' and (nx, ny) not in visited:
            return action
    return None

# Move the agent
def move(x, y, action):
    if action == 'RIGHT':
        return x, y + 1
    elif action == 'DOWN':
        return x + 1, y
    elif action == 'LEFT':
        return x, y - 1
    elif action == 'UP':
        return x - 1, y
    return x, y

# Run agent
def run_agent():
    x, y = agent_pos
    visited = set()
    steps = 0

    while True:
        visited.add((x, y))
        print(f"Step {steps}: Agent at ({x}, {y}) - {grid[x][y]}")
        if grid[x][y] == 'G':
            print(" Goal reached!")
            break
        action = choose_action(x, y, visited)
        if not action:
            print(" No valid moves. Stuck!")
            break
        x, y = move(x, y, action)
        steps += 1

run_agent()
