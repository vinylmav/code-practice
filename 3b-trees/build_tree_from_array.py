# this works for perfect heap layout
from collections import deque

from powers_of_2 import powers_of_2
from tree_node import TreeNode

levels = powers_of_2

root = [3,4,5,1,3,None,1]

def find_level(index):
    index += 1
    level = -1
    for i, power in enumerate(powers_of_2):
        if power <= index:
            level = i
        else:
            break
    return level

def build_tree(root_arr):
    n = len(root_arr) - 1
    def build(index):
        if index > n or root_arr[index] is None:
            return None
        node = TreeNode(value=root_arr[index])
        curr_level = find_level(index)
        level_start = powers_of_2[curr_level] - 1
        offset = index - level_start
        l = (powers_of_2[curr_level + 1] - 1) + 2 * offset
        r = l + 1
        node.left = build(l)
        node.right = build(r)
        return node
    return build(0)

def bfs(node):
    if node is None:
        return []
    queue = deque([node])
    bfs = []
    while queue:
        curr = queue.popleft()
        bfs.append(curr.value)
        if curr.left is not None:
            queue.append(curr.left)
        if curr.right is not None:
            queue.append(curr.right)
    return bfs

print(bfs(build_tree(root)))
