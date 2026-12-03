# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from functools import cache

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.find_diameter(root, 0)

    def find_diameter(self, node, max_diameter):
        if node is None:
            return max_diameter
        diameter = self.find_height(node.left) + self.find_height(node.right)
        max_diameter = max(diameter, max_diameter)

        left_max = self.find_diameter(node.left, max_diameter)
        max_diameter = max(left_max, max_diameter)

        right_max = self.find_diameter(node.right, max_diameter)
        return max(right_max, max_diameter)

    @cache
    def find_height(self, node):
        if node is None:
            return 0
        return max(self.find_height(node.left), self.find_height(node.right)) + 1
