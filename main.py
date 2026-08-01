from src.avl_tree import TreeNode
from src.avl_tree_algorithms import min_value_node, sum_avl_tree
from src.cable_merge import main as cable_main


def main():
    nodes = [i for i in range(10)]
    tree = None
    for node in nodes:
        tree = TreeNode.insert(tree, node)

    print(f"Tree: {nodes}")
    minimum = min_value_node(tree)
    sum_of_tree = sum_avl_tree(tree)
    print(f"Tree minimum: {minimum.data}")
    print(f"Tree sum: {sum_of_tree}\n\n")

    cable_main()


if __name__ == "__main__":
    main()
