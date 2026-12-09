class GraphNode:
    def __init__(self, val=0, neighbours=None):
        self.val = val
        self.neighbours = neighbours if neighbours is not None else []

def mirror_network(graph_node):
    if graph_node is None:
        return None
    visited_map = {}
    def helper(graph_node):
        if graph_node in visited_map:
            return visited_map[graph_node]
        copy = GraphNode(graph_node.val)
        visited_map[graph_node] = copy
        for nb in graph_node.neighbours:
            copy.neighbours.append(helper(nb))
        return copy
    return helper(graph_node)

