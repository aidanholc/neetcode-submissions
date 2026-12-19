# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from collections import deque
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        stack = deque()
        cur_node = head
        while cur_node:
            stack.append(cur_node)
            cur_node = cur_node.next
        for i in range(n):
            cur_node = stack.pop()
        if len(stack) != 0:
            cur_node = stack.pop()
            cur_node.next = cur_node.next.next if cur_node.next else None
        else:
            # Move head if we need to remove first node
            head = cur_node.next
        return head