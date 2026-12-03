from collections import deque
from tree_node import TreeNode, tree_a, tree_j

def zigzag_banner(node):
    if node is None:
        return []
    queue = deque([node])
    result = []
    ltr = True
    while queue:
        level_length = len(queue)
        level = []
        for _ in range(level_length):
            current = queue.popleft()
            level.append(current.value)
            if current.left is not None:
                queue.append(current.left)
            if current.right is not None:
                queue.append(current.right)
        if ltr:
            result.append(level)
        else:
            result.append(level[::-1])
        ltr = not ltr
    return result

print(zigzag_banner(tree_j()))
