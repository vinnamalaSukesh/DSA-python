from typing import Optional
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head, t3 = None, None
        carry = 0
        while(l1 or l2 or carry):
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
            val = val1 + val2 + carry
            carry = val // 10
            node = ListNode(val % 10)
            if t3:
                t3.next = node
                t3 = t3.next
            else:
                head = node
                t3 = head
            if l1: l1 = l1.next
            if l2: l2 = l2.next
        return head