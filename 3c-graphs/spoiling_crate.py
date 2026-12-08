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
    while queue and fresh_fruits > 0:
        level_length = len(queue)
        for _ in range(level_length):
            x, y = queue.popleft()
            # neighbours search
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nx, ny = x + dx, y + dy
                if (0 <= nx < m) and (0 <= ny < n) and grid[nx][ny] == 1 and (nx, ny) not in visited: # noqa
                    coordinate = (nx, ny)
                    visited.add(coordinate)
                    queue.append(coordinate)
        fresh_fruits -= len(queue)
        minutes += 1
    return -1 if fresh_fruits > 0 else minutes

grid = [
  [2, 1, 1],
  [1, 1, 0],
  [0, 1, 1]
]

print(spoiling_crate(grid))
