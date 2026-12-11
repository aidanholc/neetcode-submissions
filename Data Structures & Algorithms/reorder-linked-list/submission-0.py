# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from collections import deque
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow_ptr = head
        fast_ptr = head

        while fast_ptr:
            fast_ptr = fast_ptr.next.next if fast_ptr.next else None
            slow_ptr = slow_ptr.next

        end_stack = deque()
        while slow_ptr:
            end_stack.append(slow_ptr)
            slow_ptr = slow_ptr.next

        cur_node = head
        forward_ptr = head.next
        while len(end_stack) != 0:
            # n - i
            cur_node.next = end_stack.pop()
            cur_node = cur_node.next
            
            # i
            cur_node.next = forward_ptr
            cur_node = cur_node.next

            forward_ptr = forward_ptr.next
        cur_node.next = None
