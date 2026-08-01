import random

import pytest

from src.avl_tree import TreeNode
from src.avl_tree_algorithms import min_value_node


@pytest.mark.parametrize(
    "nodes,expected",
    [
        [[i for i in range(10)], 0],
        [[i for i in range(-10, 10)], -10],
    ],
)
def test_min_value_node(nodes: list[int], expected: int):
    tree = TreeNode(nodes[0])
    for node in nodes[1:]:
        tree = TreeNode.insert(tree, node)
    assert min_value_node(tree).data == expected


def test_min_value_node_empty():
    assert min_value_node(None) == None


def test_min_value_node_single():
    tree = TreeNode(1)
    assert min_value_node(tree).data == 1


def test_random_tree():
    nodes = [random.randint(-100, 100) for _ in range(100)]
    tree = TreeNode(nodes[0])
    for node in nodes[1:]:
        tree = TreeNode.insert(tree, node)
    assert min_value_node(tree).data == min(nodes)
