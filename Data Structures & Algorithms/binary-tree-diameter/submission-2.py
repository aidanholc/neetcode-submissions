# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_diameter = 0
        self.find_height(root)
        return self.max_diameter

    def find_height(self, node):
        if node is None:
            return 0
        left_height = self.find_height(node.left)
        right_height = self.find_height(node.right)

        diameter = left_height + right_height
        if diameter > self.max_diameter:
            self.max_diameter = diameter

        return max(self.find_height(node.left), self.find_height(node.right)) + 1
