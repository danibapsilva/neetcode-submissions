class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        
        maxHeap = []
        for indx, cnt in enumerate(freq):
            if cnt:
                heapq.heappush(maxHeap, (-cnt, chr(indx + ord('a'))))
        
        print(maxHeap)
        res = ""
        while len(maxHeap) >= 2:
            cnt1, ch1 = heapq.heappop(maxHeap)
            cnt2, ch2 = heapq.heappop(maxHeap)
            cnt1, cnt2 = cnt1 + 1, cnt2 + 1
            
            res = res + ch1 + ch2
            if cnt1:
                heapq.heappush(maxHeap, (cnt1, ch1))
            if cnt2:
                heapq.heappush(maxHeap, (cnt2, ch2))
        
        if maxHeap:
            cnt, ch = heapq.heappop(maxHeap)
            if cnt < -1: # has more than one remaining
                return ""
            res += ch
        return res
                
            