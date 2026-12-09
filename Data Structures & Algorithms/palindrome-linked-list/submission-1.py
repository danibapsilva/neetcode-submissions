# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # 1. Find the middle of the linked list using slow and fast pointers
        # 2. Reverse the second portion of the linked list
        # 3. Walk from the start of the 1st portion and the new reversed head (prev) of the 2nd
        # 4. If any of the two walks meet a different value, return False, otherwise return True

        slow = fast = head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        
        curr, prev = slow, None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        left, right = head, prev
        while left and right:
            if left.val != right.val:
                return False
            left, right = left.next, right.next
        
        return True