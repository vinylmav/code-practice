from collections import deque


def largest_continent(grid):
    visited = set()
    m = len(grid)
    max_area = 0
    def bfs(row, col):
        queue = deque([(row, col)])
        visited.add((row, col))
        area = 1
        while queue:
            cr, cc = queue.popleft()
            if cr > 0 and (cr - 1, cc) not in visited and grid[cr - 1][cc] != 0:
                queue.append((cr - 1, cc))
                visited.add((cr - 1, cc))
                area += 1
            if cc > 0 and (cr, cc - 1) not in visited and grid[cr][cc - 1] != 0:
                queue.append((cr, cc - 1))
                visited.add((cr, cc - 1))
                area += 1
            if cr < m - 1 and (cr + 1, cc) not in visited and grid[cr + 1][cc] != 0:
                queue.append((cr + 1, cc))
                visited.add((cr + 1, cc))
                area += 1
            if cc < n - 1 and (cr, cc + 1) not in visited and grid[cr][cc + 1] != 0:
                queue.append((cr, cc + 1))
                visited.add((cr, cc + 1))
                area += 1
        return area
    for r in range(m):
        n = len(grid[r])
        for c in range(n):
            if grid[r][c] != 0 and (r, c) not in visited:
                area = bfs(r, c)
                max_area = max(max_area, area)
    return max_area

grid = [
  [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
  [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
  [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
  [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]
]
print(largest_continent(grid))
