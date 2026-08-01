from .avl_tree import TreeNode


def min_value_node(node: TreeNode | None) -> TreeNode | None:
    if not node:
        return None
    while node.left is not None:
        node = node.left
    return node


def sum_avl_tree(node: TreeNode | None):
    if not node:
        return 0

    return sum_avl_tree(node.left) + node.data + sum_avl_tree(node.right)
