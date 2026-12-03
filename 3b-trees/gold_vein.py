import math

from tree_node import TreeNode

def gold_vein(node):
    if node is None:
        return None
    maximum = [-math.inf]
    def helper(node):
        if node is None:
            return 0
        l = helper(node.left)
        r = helper(node.right)
        maximum[0] = max(maximum[0], node.value, l + node.value, r + node.value, l + r + node.value)
        return max(l, r, 0) + node.value
    helper(node)
    return maximum

print(gold_vein(TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))))
print(gold_vein(TreeNode(2, TreeNode(-1), TreeNode(-2))))
print(gold_vein(TreeNode(-3)))
