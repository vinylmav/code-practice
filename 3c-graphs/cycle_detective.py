from collections import deque


def cycle_detective(n, edges):
    # build the adjacency list
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    visited = set()
    def rover(computer):
        """returns true if there is a cycle"""
        queue = deque([(computer, -1)])
        visited.add(computer)
        while queue:
            c_comp, cc_parent = queue.popleft()
            for n_comp in adj[c_comp]:
                if n_comp in visited:
                    if n_comp != cc_parent:
                        return True
                else:
                    visited.add(n_comp)
                    queue.append((n_comp, c_comp))
        return False
    # helicopter here, because there are isolated regions.
    for computer in range(len(adj)):
        if computer not in visited:
            # drop a rover here to explore
            if rover(computer):
                return True
    return False

n = 4
edges = [[0, 1], [1, 2], [2, 0]]
print(cycle_detective(n, edges))
