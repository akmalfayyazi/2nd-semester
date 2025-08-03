class Node:
    def __init__(self, value):
        self.value = value
        self.children = []
        self.parent = None

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

class Solution:
    def get_sum(self, node):
        total = node.value
        for child in node.children:
            total += self.get_sum(child)
        return total

    def reorder_tree(self, node, X):
        for child in node.children:
            self.reorder_tree(child, X)
        
        current_sum = self.get_sum(node)
        if current_sum > X:
            node.children.reverse()

    def flatten_node_order(self, node):
        if not node:
            return []
        
        result = []
        queue = [node]
        
        while queue:
            current = queue.pop(0)
            result.append(current.value)  
            
            for child in current.children:
                queue.append(child)
                
        return result

def build_tree(id, indexes):
    nodes = [Node(i) for i in id]
    for a, b in indexes:
        nodes[a].add_child(nodes[b])
    return nodes[0]

N, X = map(int, input().split())              
id = list(map(int, input().split()))        
indexes = []
for _ in range(N - 1):
    index = tuple(map(int, input().split()))
    indexes.append(index)

root = build_tree(id, indexes)

s = Solution()
s.reorder_tree(root, X)

print(*s.flatten_node_order(root))

# 7 10
# 5 2 3 8 1 6 7
# 0 1
# 0 2
# 0 3
# 1 4
# 3 5
# 3 6