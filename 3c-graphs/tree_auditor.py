from collections import deque


def tree_auditor(n, edges):
    if len(edges) != n - 1:
        return False
    # build the adjacency list
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    visited = set()
    # visited.add(0)
    # def dfs(node, parent):
    #     for neighbour in adj[node]:
    #         if neighbour in visited:
    #             if neighbour != parent:
    #                 return False
    #         else:
    #             visited.add(neighbour)
    #             if not dfs(neighbour, node):
    #                 return False
    #     return True
    # one rover is enough, since there shouldn't be any isolated regions.
    # if not dfs(0, -1):
        # return False
    ### switched to bfs since python's recursion limit cant handle the given n <= 2000 case. #noqa
    queue = deque([(0, -1)])
    visited.add(0)
    def rover():
        while queue:
            c_server, cs_parent  = queue.popleft()
            for adj_server in adj[c_server]:
                if adj_server in visited:
                    if adj_server != cs_parent:
                        return False
                else:
                    visited.add(adj_server)
                    queue.append((adj_server, c_server))
        return True
    if not rover():
        return False
    return len(visited) == n

n = 4
edges = [[0,1],[2,3],[1,2]]
print(tree_auditor(n, edges))
