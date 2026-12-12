from tree_node import tree_j


def count_leaf_nodes(node):
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaf_nodes(node.left) + count_leaf_nodes(node.right)

def count_single_child_nodes(node):
    if node is None:
        return 1
    if node.left is None and node.right is None:
        return 0
    return count_single_child_nodes(node.left) + count_single_child_nodes(node.right)

def search(node, value):
    if node is None:
        return False
    return node.val == value or search(node.left, value) or search(node.right, value)

print(count_single_child_nodes(tree_j()))
