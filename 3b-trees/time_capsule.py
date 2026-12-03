from tree_node import TreeNode, tree_a

def seal(node):
    string = []
    def helper(node):
        if node is None:
            string.append('n')
            return
        string.append(str(node.value))
        helper(node.left)
        helper(node.right)
    helper(node)
    return ','.join(string)

def unseal(string):
    if not string:
        return None
    string = string.split(',')
    ptr = [0]
    def helper(string):
        if string[ptr[0]] == 'n':
            ptr[0] += 1
            return None
        new_node = TreeNode(int(string[ptr[0]]))
        ptr[0] += 1
        new_node.left = helper(string)
        new_node.right = helper(string)
        return new_node
    return helper(string)
