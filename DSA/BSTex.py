
# Binary Search Tree (BST)

class BSTNode:
    def __init__(self, data):
        self.left = None
        self.data = data
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert a new node
    def insert(self, data):
        new_node = BSTNode(data)

        if self.root is None:
            self.root = new_node
            return

        temp = self.root

        while True:
            if data < temp.data:
                if temp.left is None:
                    temp.left = new_node
                    return
                else:
                    temp = temp.left

            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                else:
                    temp = temp.right

    # Inorder Traversal
    def inorder(self, temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.data, end=" ")
            self.inorder(temp.right)


# Main Program
if __name__ == "__main__":

    print("\n--- Testing Binary Search Tree ---")

    BinarySearchTree = BST()

    BinarySearchTree.insert(10)
    BinarySearchTree.insert(5)
    BinarySearchTree.insert(20)

    print("Inorder Traversal:")
    BinarySearchTree.inorder(BinarySearchTree.root)

    print()
