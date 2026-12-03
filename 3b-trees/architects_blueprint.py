class TreeNode:
    def __init__(self, value, left=None, right=None) -> None:
        self.value = value
        self.left = left
        self.right = right

def architects_blueprint(preorder, inorder):
    if not preorder:
        return None
    index_map = {val: i for i, val in enumerate(inorder)}
    ptr = [0]
    def helper():
        value = preorder[ptr[0]]
        i = index_map[value]
        index_map[value] = -1
        new_node = TreeNode(value)
        ptr[0] += 1
        if i > 0 and index_map[inorder[i - 1]] != -1:
            new_node.left =helper()
        if i < len(preorder) - 1 and index_map[inorder[i + 1]] != -1:
            new_node.right = helper()
        return new_node
    return helper()

def pre_order(node):
    if node is None:
        return
    print(node.value)
    pre_order(node.left)
    pre_order(node.right)

preorder = [1, 2, 4, 5, 3, 6, 7]
inorder = [4, 2, 5, 1, 6, 3, 7]
pre_order(architects_blueprint(preorder, inorder))

### textbook solution that workd better and explainable in interview side.
def build_tree(preorder, inorder):
    index_map = {val: i for i, val in enumerate(inorder)}
    ptr = [0]
    def helper(lo, hi):
        if lo > hi:
            return None
        value = preorder[ptr[0]]
        ptr[0] += 1
        new_node = TreeNode(value)
        # the key part that solves this question is identifying the subtree limits for a given node # noqa: e501
        mid = index_map[value]
        new_node.left = helper(lo, mid - 1)
        new_node.right = helper(mid + 1, hi)
        return new_node
    return helper(0, len(preorder) - 1)
