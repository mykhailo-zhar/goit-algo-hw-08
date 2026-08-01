from .avl_tree import TreeNode


def min_value_node(node: TreeNode | None) -> TreeNode | None:
    """
    Find min value in a tree (sift through left outmost branch)

    Args:
        node (TreeNode | None): A tree node

    Returns:
        TreeNode | None: The node with minimum value
    """
    if not node:
        return None
    while node.left is not None:
        node = node.left
    return node


def sum_avl_tree(node: TreeNode | None):
    """
    Sums avl tree using in-order traversal.

    Args:
        node (TreeNode | None): A tree node

    Returns:
        int | float: A summed value
    """
    if not node:
        return 0

    return sum_avl_tree(node.left) + node.data + sum_avl_tree(node.right)
