from n_ary_tree import tree

def preorder(tree, node):
    print(node)
    if node in tree:
        for child in tree[node]:
            preorder(tree, child)

def postorder(tree, node):
    if node in tree:
        for child in tree[node]:
            postorder(tree, child)
    print(node)

preorder(tree, 1)