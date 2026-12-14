
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None
        self.height = 1


class AVL:
    def get_height(self, root):
        if root is None:
            return 0
        return root.height

    def get_balance(self, root):
        if root is None:
            return 0
        return self.get_height(root.left) - self.get_height(root.right)

    # Right Rotation (LL Case)
    def right_rotate(self, z):
        y = z.left
        t2 = y.right

        y.right = z
        z.left = t2

        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))

        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        return y

    # Left Rotation (RR Case)
    def left_rotate(self, z):
        y = z.right
        t2 = y.left

        y.left = z
        z.right = t2

        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))

        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        return y

    # Insert Node
    def insert(self, root, value):

        if root is None:
            return Node(value)

        if value < root.data:
            root.left = self.insert(root.left, value)

        elif value > root.data:
            root.right = self.insert(root.right, value)

        else:
            return root

        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))

        balance = self.get_balance(root)

        # LL Case
        if balance > 1 and value < root.left.data:
            return self.right_rotate(root)

        # RR Case
        if balance < -1 and value > root.right.data:
            return self.left_rotate(root)

        # LR Case
        if balance > 1 and value > root.left.data:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RL Case
        if balance < -1 and value < root.right.data:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    # Inorder Traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


# Main Program
tree = AVL()
root = None

n = int(input("Enter number of nodes: "))

for i in range(n):
    value = int(input("Enter value: "))
    root = tree.insert(root, value)

print("Inorder Traversal:")
tree.inorder(root)