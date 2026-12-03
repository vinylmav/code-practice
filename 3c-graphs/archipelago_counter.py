visited = set()

adj = [[]]

def dfs(node):
    if node in visited:
        return
    visited.add(node)
    for neighbour in adj[node]:
        dfs(neighbour)

from collections import deque

def bfs (start, adj, visited):
    visited.append(start)
    queue = deque([start])
    while queue:
        curr = queue.popleft()
        for neighbour in adj[curr]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
