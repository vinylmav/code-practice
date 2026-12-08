from tree_node import tree_f


def hidden_treasure_paths(node, target):
    prefix_vault = {0: 1}
    ans = [0]
    def helper(node, target, prefix_sum):
        if node is None:
            return
        prefix_sum += node.value
        key = prefix_sum - target
        if key in prefix_vault and prefix_vault[key] > 0:
            ans[0] += prefix_vault[key]
        prefix_vault[prefix_sum] = prefix_vault.get(prefix_sum, 0) + 1
        helper(node.left, target, prefix_sum)
        helper(node.right, target, prefix_sum)
        prefix_vault[prefix_sum] = prefix_vault.get(prefix_sum, 0) - 1
        return
    helper(node, target, 0)
    return ans[0]

print(hidden_treasure_paths(tree_f(), 7))

