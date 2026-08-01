from src.avl_tree import TreeNode


def test_tree():
    nodes = [i for i in range(5)]
    tree = TreeNode(nodes[0])
    for node in nodes[1:]:
        tree = TreeNode.insert(tree, node)
    assert isinstance(tree.data, int)
    assert tree.height > 0
    assert isinstance(tree.left, TreeNode)
    assert isinstance(tree.right, TreeNode)
