class BinaryTreeNode:
    def __init__(self, val = 0, left = None, right = None):
        self.val = val 
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: BinaryTreeNode) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

def build_tree(values):
    if not values or values[0] is None:
        return None
    nodes = [BinaryTreeNode(val) if val is not None else None for val in values]
    kids = nodes[::-1]
    root = kids.pop()
    for node in nodes:
        if node:
            if kids: node.left = kids.pop()
            if kids: node.right = kids.pop()
    return root

arr = [3,9,20,None,None,15,7]
root = build_tree(arr)

s = Solution()
print(s.maxDepth(root))
