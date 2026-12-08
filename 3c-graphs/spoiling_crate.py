from collections import deque


def spoiling_crate(grid):
    visited = set()
    minutes = 0
    fresh_fruits = 0
    # pick coordinates to drop the rovers at once
    seeded_coordinates = []
    m = len(grid)
    n = len(grid[0])
    for r in range(m):
        for c in range(n):
            cell = grid[r][c]
            if cell == 2:
                seeded_coordinates.append((r, c))
            elif cell == 1:
                fresh_fruits += 1
    queue = deque(seeded_coordinates)
    while queue:
        if fresh_fruits == 0:
            break
        level_length = len(queue)
        for _ in range(level_length):
            x, y = queue.popleft()
            # neighbours search
            if (0 <= x - 1 < m) and grid[x - 1][y] == 1 and (x - 1, y) not in visited:
                visited.add((x - 1, y))
                queue.append((x - 1, y))
            if (0 <= x + 1 < m) and grid[x + 1][y] == 1 and (x + 1, y) not in visited:
                visited.add((x + 1, y))
                queue.append((x + 1, y))
            if (0 <= y - 1 < n) and grid[x][y - 1] == 1 and (x, y - 1) not in visited:
                visited.add((x, y - 1))
                queue.append((x, y - 1))
            if (0 <= y + 1 < n) and grid[x][y + 1] == 1 and (x, y + 1) not in visited:
                visited.add((x, y + 1))
                queue.append((x, y + 1))
        fresh_fruits -= len(queue)
        minutes += 1
    return -1 if fresh_fruits > 0 else minutes

grid = [
  [2, 1, 1],
  [1, 1, 0],
  [0, 1, 1]
]

print(spoiling_crate(grid))
