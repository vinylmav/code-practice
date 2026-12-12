from collections import deque


def twin_coast_ridge(grid):
    m = len(grid)
    n = len(grid[0])
    top_row = [(0, r) for r in range(n)]
    left_col = [(c, 0) for c in range(m)]
    bottom_row = [(m - 1, r) for r in range(n)]
    right_col = [(c, n - 1) for c in range(m)]
    west_reachable = set(top_row + left_col)
    east_reachable = set(bottom_row + right_col)
    def rovers(starters):
        queue = deque(starters)
        while queue:
            x, y = queue.popleft()
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                cx, cy = x + dx, y + dy
                if (0 <= cx < m) and (0 <= cy < n) and (cx, cy) not in starters and grid[cx][cy] >= grid[x][y]: #noqa
                    starters.add((cx, cy))
                    queue.append((cx, cy))
    rovers(west_reachable)
    rovers(east_reachable)
    return [(x, y) for (x, y) in west_reachable if (x, y) in east_reachable]

a = [
  [1, 2, 2, 3, 5],
  [3, 2, 3, 4, 4],
  [2, 4, 5, 3, 1],
  [6, 7, 1, 4, 5],
  [5, 1, 1, 2, 4]
]
b = [[1]]
assert set(map(tuple, twin_coast_ridge(a))) == {(0, 4), (1, 3), (1, 4), (2, 2), (3, 0), (3, 1), (4, 0)} #noqa
assert set(map(tuple, twin_coast_ridge(b))) == {(0, 0)}
assert set(map(tuple, twin_coast_ridge([[5, 5], [5, 5]]))) == {(0, 0), (0, 1), (1, 0), (1, 1)} #noqa
assert set(map(tuple, twin_coast_ridge([[1, 2, 2, 1]]))) == {(0, 0), (0, 1), (0, 2), (0, 3)} #noqa
assert set(map(tuple, twin_coast_ridge([[10, 2, 10], [10, 5, 10]]))) == {(0, 0), (0, 2), (1, 0), (1, 1), (1, 2)} #noqa
print("All test cases pass!")
