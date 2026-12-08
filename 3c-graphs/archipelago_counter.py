def archipelago_counter(grid):
    islands = 0
    visited = set()
    def dfs(row, col, m, n):
        if not (0 <= row < m) or not (0 <= col < n) or grid[row][col] == "0" or (row, col) in visited: #noqa
            return
        visited.add((row, col))
        dfs(row, col + 1, m, n)
        dfs(row + 1, col, m, n)
        dfs(row - 1, col, m, n)
        dfs(row, col - 1, m, n)
    m = len(grid)
    for r in range(m):
        n = len(grid[r])
        for c in range(n):
            if grid[r][c] != "0" and (r, c) not in visited:
                islands += 1
                dfs(r, c, m, n)
    return islands

grid = [
  ["1", "1", "0", "0", "0"],
  ["1", "1", "0", "0", "0"],
  ["0", "0", "1", "0", "0"],
  ["0", "0", "0", "1", "1"]
]
print(archipelago_counter(grid))
