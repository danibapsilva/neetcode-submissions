import math

class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        heap, totalCount = [], 0
        for giftCount in gifts:
            totalCount += giftCount
            heapq.heappush(heap, -giftCount)
        
        for _ in range(k):
            currMax = -heapq.heappop(heap)
            sqrt = math.floor(math.sqrt(currMax))
            
            heapq.heappush(heap, -sqrt)
            totalCount -= (currMax - sqrt)
        return totalCount
