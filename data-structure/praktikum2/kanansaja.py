class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)
        
    def _insert(self, node, value):
        if node is None:
            return Node(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        else:
            node.right = self._insert(node.right, value)
        return node

    def sum_right_leaves(self):
        return self.dfs(self.root, None, 0)
        
    def dfs(self, node, parent, current_num):
        if node is None:
            return 0
        current_num = current_num * 10 + node.value
        if node.left is None and node.right is None:
            if parent and parent.right == node:
                return current_num
            return 0
        return self.dfs(node.left, node, current_num) + self.dfs(node.right, node, current_num)

digits = list(map(int, input().split()))

tree = BST()
for d in digits:
    tree.insert(d)

print(tree.sum_right_leaves())

# 6 2 8 1 4 3 9