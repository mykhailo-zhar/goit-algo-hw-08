from typing import Self, TypeVar

T = TypeVar("T")


class TreeNode[T]:
    def __init__(self, data: T) -> None:
        self.data = data
        self.left: Self | None = None
        self.right: Self | None = None
        self.height: int = 1

    @staticmethod
    def getHeight(node: "TreeNode | None") -> int:
        if not node:
            return 0
        return node.height

    @staticmethod
    def getBalance(node: "TreeNode | None") -> int:
        if not node:
            return 0
        return TreeNode.getHeight(node.left) - TreeNode.getHeight(node.right)

    @staticmethod
    def rightRotate(y: "TreeNode") -> "TreeNode":
        print("Rotate right on node", y.data)
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        y.height = 1 + max(TreeNode.getHeight(y.left), TreeNode.getHeight(y.right))
        x.height = 1 + max(TreeNode.getHeight(x.left), TreeNode.getHeight(x.right))
        return x

    @staticmethod
    def leftRotate(x: "TreeNode") -> "TreeNode":
        print("Rotate left on node", x.data)
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        x.height = 1 + max(TreeNode.getHeight(x.left), TreeNode.getHeight(x.right))
        y.height = 1 + max(TreeNode.getHeight(y.left), TreeNode.getHeight(y.right))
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
            TreeNode.getHeight(node.left), TreeNode.getHeight(node.right)
        )
        balance = TreeNode.getBalance(node)

        # Balancing the tree
        # Left Left
        if balance > 1 and TreeNode.getBalance(node.left) >= 0:
            return TreeNode.rightRotate(node)

        # Left Right
        if balance > 1 and TreeNode.getBalance(node.left) < 0:
            node.left = TreeNode.leftRotate(node.left)
            return TreeNode.rightRotate(node)

        # Right Right
        if balance < -1 and TreeNode.getBalance(node.right) <= 0:
            return TreeNode.leftRotate(node)

        # Right Left
        if balance < -1 and TreeNode.getBalance(node.right) > 0:
            node.right = TreeNode.rightRotate(node.right)
            return TreeNode.leftRotate(node)

        return node
