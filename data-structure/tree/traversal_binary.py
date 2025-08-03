from bst_tree import root, bst

def inorder(node):
    if node:
        inorder(node.left)
        print(node.val)
        inorder(node.right)

def preorder(root):
    if root:
        print(root.val)
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.val)

preorder(root)