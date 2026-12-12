from collections import deque

from tree_node import TreeNode


def tree_builder(arr):
    if not arr or arr[0] is None:
        return None
    root = TreeNode(value=arr[0])
    i = 1
    n = len(arr)
    queue = deque([root])
    while deque and i < n:
        node = queue.popleft()
        if arr[i] is not None:
            node.left = TreeNode(value=arr[i])
            queue.append(node.left)
        i += 1
        if i < n and arr[i] is not None:
            node.right = TreeNode(value=arr[i])
            queue.append(node.right)
        i += 1
    return root
