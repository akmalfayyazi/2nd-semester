from collections import deque
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        if not self.root:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert_recursive(node.right, value)
    
    def get_outer_sum(self):
        if not self.root:
            return 0
        
        outer_sum = 0
        queue = deque([(self.root, 0)])  # (node, level)
        levels = {}  # Menyimpan node berdasarkan level
        
        # BFS untuk mengelompokkan node berdasarkan level
        while queue:
            node, level = queue.popleft()
            if level not in levels:
                levels[level] = []
            levels[level].append(node.value)
            
            if node.left:
                queue.append((node.left, level + 1))
            if node.right:
                queue.append((node.right, level + 1))
        
        # Ambil elemen paling kiri (0) dan kanan (-1) dari setiap level
        for level in levels:
            nodes = levels[level]
            outer_sum += nodes[0]  # Paling kiri
            if len(nodes) > 1:     # Paling kanan, hanya jika bukan elemen yang sama
                outer_sum += nodes[-1]
        
        return outer_sum

n, s = map(int, input().split())
bst = BST()
for _ in range(n):
    bst.insert(int(input()))

total = bst.get_outer_sum()
if total <= s:
    print("Yeyy")
else:
    print("Bleh")

# 5 10
# 3
# 1
# 4
# 0
# 2