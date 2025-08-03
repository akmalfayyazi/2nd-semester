class Node:
    def __init__(self, val):
        self.val = val
        self.children = []

def new_tree():
    return dict()

def add_child(tree:dict, parent, child):
    if tree.get(parent) != None:
        tree[parent].append(child)
    else:
        tree[parent] = [child]

def count_height(tree: dict, parent):
    if tree.get(parent) == None or parent not in tree.keys():
        return 1
    max_child_height = 0
    for child in tree[parent]:
        child_height = count_height(tree, child)
        max_child_height = max(max_child_height, child_height)
    return 1 + max_child_height

tree = new_tree()
add_child(tree, 1, 2)
add_child(tree, 1, 5)
add_child(tree, 2, 3)
add_child(tree, 2, 4)
add_child(tree, 2, 8)
add_child(tree, 5, 7)
add_child(tree, 5, 10)
print(tree)

root = Node(1)
child1 = Node(2)
child2 = Node(3)
child3 = Node(4)
grandchild = Node(5)
root.children = [child1, child2, child3]
child1.children = [grandchild]