# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        before = dummy = ListNode(0, head)
        for _ in range(left - 1):
            before = before.next
        
        prev, curr = None, before.next
        for _ in range(right - left + 1):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        before.next.next, before.next = curr, prev
        return dummy.next