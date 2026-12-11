# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.good_count = 0

    def goodNodes(self, root: TreeNode) -> int:
        self.good_count = 0
        self.find_max(root, root.val)
        return self.good_count
        

    def find_max(self, node, cur_max):
        if not node:
            return 

        if node.val >= cur_max:
            self.good_count += 1
            cur_max = node.val
        self.find_max(node.left, cur_max)
        self.find_max(node.right, cur_max)
        
