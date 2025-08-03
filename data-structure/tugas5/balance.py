from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def balanceBST(self, root):
        inorder = []
        self.inorder(root, inorder)

        return self.create_balanced_bst(inorder, 0, len(inorder) - 1)

    def inorder(self, root, inorder):
        if root:
            self.inorder(root.left, inorder)
            inorder.append(root.val)
            self.inorder(root.right, inorder)

    def create_balanced_bst(self, inorder, start, end):
        if start > end:
            return None

        mid = start + (end - start) // 2

        left_subtree = self.create_balanced_bst(inorder, start, mid - 1)
        right_subtree = self.create_balanced_bst(inorder, mid + 1, end)

        node = TreeNode(inorder[mid], left_subtree, right_subtree)
        return node

root = TreeNode(1)
root.right = TreeNode(2)
root.right.right = TreeNode(3)
root.right.right.right = TreeNode(4)

s = Solution()
balanced = s.balanceBST(root)

def level_order(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    return result

print(level_order(balanced))