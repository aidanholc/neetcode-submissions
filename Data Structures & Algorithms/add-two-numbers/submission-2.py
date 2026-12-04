# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        def addition_helper(n1, n2, carry_bit):
            val = n1 + n2 + carry_bit
            if val >= 10:
                val %= 10
                carry_bit = 1
            else:
                carry_bit = 0
            return val, carry_bit

        return_list = ListNode()
        cur_node = return_list

        carry_bit = 0
        n_digits = 0
        while l1 or l2:
            n_digits += 1
            # End early if only 1 list continues and we don't need to carry
            if ((l1 is not None) + (l2 is not None) == 1) and carry_bit == 0:
                if l1:
                    cur_node.val = l1.val
                    cur_node.next = l1.next
                    return return_list
                else:
                    cur_node.val = l2.val
                    cur_node.next = l2.next
                    return return_list

            l1_val = 0 if not l1 else l1.val
            l2_val = 0 if not l2 else l2.val
            carry_helper = 0

            add_val, carry_bit = addition_helper(l1_val, l2_val, carry_bit)
            cur_node.val = add_val

            if (l1 and l1.next) or (l2 and l2.next):
                cur_node.next = ListNode()
                cur_node = cur_node.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        
        # Fix last value
        if carry_bit == 1:
            cur_node.next = ListNode(val=1, next=None)

        return return_list