# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        min_val = min(p.val, q.val)
        max_val = max(p.val, q.val)

        cur_val = root.val
        cur_node = root
        parent_node = None

        both_left = cur_val >= max_val and cur_val > min_val
        both_right = cur_val <= min_val and cur_val < max_val
        while (cur_node.left or cur_node.right) and (both_left or both_right):
            if cur_node in {p, q}:
                return cur_node
            parent_node = cur_node
            if both_left:
                cur_node = cur_node.left
            elif both_right:
                cur_node = cur_node.right
            
            cur_val = cur_node.val
            both_left = cur_val >= max_val and cur_val > min_val
            both_right = cur_val <= min_val and cur_val < max_val

        if parent_node in {p, q}:
            return parent_node
        return cur_node