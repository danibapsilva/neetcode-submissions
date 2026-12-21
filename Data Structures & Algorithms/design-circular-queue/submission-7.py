class ListNode:
    def __init__(self, value: Optional[int] = 0) -> None:
        self.value = value
        self.prev = self.next = None

class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity, self.size = k, 0
        self.left, self.right = ListNode(), ListNode()
        self.left.next, self.right.prev = self.right, self.left

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        
        curr = ListNode(value)
        curr.prev, curr.next = self.right.prev, self.right
        self.right.prev.next = self.right.prev = curr
        self.size += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
  
        self.left.next.next.prev, self.left.next = self.left, self.left.next.next
        self.size -= 1
        return True

    def Front(self) -> int:
        return -1 if self.isEmpty() else self.left.next.value

    def Rear(self) -> int:
        return -1 if self.isEmpty() else self.right.prev.value

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()