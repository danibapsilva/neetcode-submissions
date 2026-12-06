# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = curr = head
        while curr and curr.next:
            temp = curr.next
            curr.next = ListNode(self.findGCD(curr.val, curr.next.val))
            curr.next.next = temp
            curr = temp

        return dummy
    
    def findGCD(self, x: int, y: int) -> int:
        while y:
            x, y = y, x % y
        return x
