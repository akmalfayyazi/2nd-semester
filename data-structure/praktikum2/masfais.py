def new_tree():
    return dict()

def add_child(tree: dict, parent, child):
    if parent not in tree:
        tree[parent] = []
    tree[parent].append(child)
    if child not in tree:
        tree[child] = []

def remove_node(tree: dict, target):
    for _, children in list(tree.items()):
        if target in children:
            children.remove(target)
    remove_all(target)

def remove_all(node):
    for child in tree.get(node, []):
        remove_all(child)
    tree.pop(node, None)

def calculate_height(tree: dict, node):
    if not tree.get(node):
        return 1
    return 1 + max(calculate_height(tree, child) for child in tree[node])

n = int(input())
leaves = list(map(int, input().split()))
q = int(input())

tree = new_tree()
for leaf in leaves:
    add_child(tree, leaf, None)
for leaf in leaves:
    tree[leaf] = [child for child in tree[leaf] if child is not None]

siram = 0
root = None

for i in range(q):
    cmd = input().split()
    if i == 0 and cmd[0] == 'cangkok':
        root = int(cmd[1])
    if cmd[0] == 'cangkok':
        add_child(tree, int(cmd[1]), int(cmd[2]))
    elif cmd[0] == 'potong':
        remove_node(tree, int(cmd[1]))
    elif cmd[0] == 'siram':
        siram += 1

final_height = calculate_height(tree, root) + siram
print(final_height)

# 8
# 1 2 3 4 5 6 7 8
# 11
# cangkok 1 2
# cangkok 1 3
# cangkok 2 4
# cangkok 2 5
# cangkok 5 6
# cangkok 5 7
# cangkok 5 8
# potong 8
# potong 2
# siram 
# siram