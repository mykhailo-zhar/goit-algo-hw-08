import random

import pytest

from src.avl_tree import TreeNode
from src.avl_tree_algorithms import sum_avl_tree


@pytest.mark.parametrize(
    "nodes",
    [
        [i for i in range(10)],
        [i for i in range(-10, 10)],
        list({random.randint(-100, 100) for _ in range(100)}),
    ],
)
def test_min_value_node(nodes: list[int]):
    tree = None
    for node in nodes:
        tree = TreeNode.insert(tree, node)

    try:
        assert sum_avl_tree(tree) == sum(nodes)
    except AssertionError:
        if len(nodes) < 100:
            print(nodes)
        raise


def test_min_value_node_empty():
    assert sum_avl_tree(None) == 0


def test_min_value_node_single():
    tree = TreeNode(1)
    assert sum_avl_tree(tree) == 1
