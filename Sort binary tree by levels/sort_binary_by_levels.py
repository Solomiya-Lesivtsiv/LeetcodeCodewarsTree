class Node:
    def __init__(self, L, R, n):
        self.left = L
        self.right = R
        self.value = n
def tree_by_levels(node: Node):
    if node is None:
        return []
    nodes = [node]
    result = []
    for n in nodes:
        result.append(n.value)
        if n.left:
            nodes.append(n.left)
        if n.right:
            nodes.append(n.right)
    return result