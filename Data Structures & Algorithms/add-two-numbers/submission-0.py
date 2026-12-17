# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l2copy = l2
        carry = 0
        # point dummy and prev at l1 by default (assume l1 is larger for now)
        dummy = prev = ListNode()
        dummy.next = prev.next = l1

        while l1 or l2 :
            if not l1:
                # l2 is larger => point there
                dummy.next = l2copy
            n1 = l1.val if l1 else 0
            n2 = l2.val if l2 else 0
            # calculate digit
            total = carry + n1 + n2
            val = total % 10
            carry = total // 10
            # update both vals incase l2 is larger
            if l1:
                l1.val = val
            if l2:
                l2.val = val
            # only point prev at l2 if it's larger than l1
            prev = l1 if l1 else l2
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        if carry:
            digit = ListNode(carry)
            prev.next = digit
            
        return dummy.next