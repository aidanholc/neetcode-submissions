# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        global is_balanced
        is_balanced = True
        self.get_height(root)
        return is_balanced

    def get_height(self, node):
        if not node:
            return 0
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        if abs(left_height - right_height) > 1:
            global is_balanced
            is_balanced = False

        return max(left_height, right_height) + 1
        