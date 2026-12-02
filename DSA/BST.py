class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

# Functions to insert a node
def insert(root,data):
    if root is None:
        return Node(data)
    
    if data<root.data:
        root.left=insert(root.left,data)

    elif data>root.data:
            root.right=insert(root.right,data)

    return root

# Inorder Traversal
def inorder(root):

     if root is not None:
          inorder(root.left)
          print(root.data, end=" ")
          inorder(root.right)

# Creating BST
root =None
values=[50,30,70,20,40,60,80]

for value in values:
     root=insert(root,value)

#Display BST
print("inorder Traversal:")
inorder(root)
    
