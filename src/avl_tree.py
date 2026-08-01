from typing import Self, TypeVar

T = TypeVar("T")


class TreeNode[T]:
    def __init__(self, data: T) -> None:
        self.data = data
        self.left: Self | None = None
        self.right: Self | None = None
        self.height: int = 1

    def __repr__(self) -> str:
        return f"TreeNode(data={self.data})"

    @staticmethod
    def get_height(node: "TreeNode | None") -> int:
        if not node:
            return 0
        return node.height

    @staticmethod
    def get_balance(node: "TreeNode | None") -> int:
        if not node:
            return 0
        return TreeNode.get_height(node.left) - TreeNode.get_height(node.right)

    @staticmethod
    def right_rotate(y: "TreeNode") -> "TreeNode":
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        y.height = 1 + max(TreeNode.get_height(y.left), TreeNode.get_height(y.right))
        x.height = 1 + max(TreeNode.get_height(x.left), TreeNode.get_height(x.right))
        return x

    @staticmethod
    def left_rotate(x: "TreeNode") -> "TreeNode":
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        x.height = 1 + max(TreeNode.get_height(x.left), TreeNode.get_height(x.right))
        y.height = 1 + max(TreeNode.get_height(y.left), TreeNode.get_height(y.right))
        return y

    @staticmethod
    def insert[T](node: "TreeNode | None", data: T) -> "TreeNode":
        if not node:
            return TreeNode(data)

        if data < node.data:
            node.left = TreeNode.insert(node.left, data)
        elif data > node.data:
            node.right = TreeNode.insert(node.right, data)

        # Update the balance factor and balance the tree
        node.height = 1 + max(
            TreeNode.get_height(node.left), TreeNode.get_height(node.right)
        )
        balance = TreeNode.get_balance(node)

        # Balancing the tree
        # Left Left
        if balance > 1 and TreeNode.get_balance(node.left) >= 0:
            return TreeNode.right_rotate(node)

        # Left Right
        if balance > 1 and TreeNode.get_balance(node.left) < 0:
            node.left = TreeNode.left_rotate(node.left)
            return TreeNode.right_rotate(node)

        # Right Right
        if balance < -1 and TreeNode.get_balance(node.right) <= 0:
            return TreeNode.left_rotate(node)

        # Right Left
        if balance < -1 and TreeNode.get_balance(node.right) > 0:
            node.right = TreeNode.right_rotate(node.right)
            return TreeNode.left_rotate(node)

        return node
