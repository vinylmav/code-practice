from tree_node import TreeNode, tree_a

def vine_maker(node):
    if node is None:
        return None
    if node.left is None and node.right is None:
        return node
    l = vine_maker(node.left)
    r = vine_maker(node.right)
    left_head = node.left
    node.left = None
    if l is not None:
        l.right = node.right
        node.right = left_head
    return r or l or node

def bfs(node):
    from collections import deque
    if node is None:
        return []
    queue = deque([node])
    result = []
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
        result.append(level)
    return result
