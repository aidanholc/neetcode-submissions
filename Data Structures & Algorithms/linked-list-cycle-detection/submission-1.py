# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return False
        slow_ptr = head
        fast_ptr = head

        while fast_ptr:
            fast_ptr = fast_ptr.next.next if fast_ptr.next else None
            slow_ptr = slow_ptr.next
            if fast_ptr == slow_ptr:
                return True
        return False