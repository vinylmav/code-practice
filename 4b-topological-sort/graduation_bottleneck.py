from collections import deque


def graduation_bottleneck(n, rules):
    in_degrees = [0] * n
    adj = [[] for _ in range(n)]
    for rule in rules:
        take, then = rule[1], rule[0]
        adj[take].append(then)
        in_degrees[then] += 1
    queue = deque()
    for i, in_degree in enumerate(in_degrees):
        if in_degree == 0:
            queue.append(i)
    courses = len(queue)
    while queue:
        curr = queue.popleft()
        for nb in adj[curr]:
            in_degrees[nb] -= 1
            if in_degrees[nb] == 0:
                queue.append(nb)
                courses += 1
    return courses == n

assert graduation_bottleneck(2, [[1, 0]])
assert not graduation_bottleneck(2, [[1, 0], [0, 1]])
assert graduation_bottleneck(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
assert not graduation_bottleneck(4, [[1, 0], [2, 1], [3, 2], [1, 3]])
print("All test cases are passed!")
