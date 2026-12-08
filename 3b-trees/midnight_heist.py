from tree_node import TreeNode


def midnight_heist(node):
    if node is None:
        return [0, 0]
    lns, ls = midnight_heist(node.left)
    rns, rs = midnight_heist(node.right)
    ns = node.value + ls + rs
    s = max(lns, ls) + max(rns, rs)
    return [ns, s]

root = TreeNode(10, TreeNode(1, TreeNode(100), TreeNode(100)), TreeNode(1000))
print(max(midnight_heist(root)))

