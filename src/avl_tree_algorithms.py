from .avl_tree import TreeNode


def min_value_node(node: TreeNode | None) -> TreeNode | None:
    current = node
    if current is None:
        return None
    while current.left is not None:
        current = current.left
    return current
