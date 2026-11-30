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

        # Only works because the before node is always one before start of reverse
        # and the curr node ends up being always one after reverse, so we can store
        # before, and its next value will be the new tail of the reversed portion
        # so by the end, the tail needs to point to the after part of the list
        # which again is identified by curr, and new head of the reversed portion
        # is linked by making the before portion point to it.
        # more formally, to link tail to after: before.next.next = curr
        # and to linked before to head: before.next = prev