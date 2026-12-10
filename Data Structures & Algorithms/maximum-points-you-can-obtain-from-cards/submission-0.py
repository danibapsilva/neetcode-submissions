class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        n = len(cardPoints)
        total = sum(cardPoints[n - k:]) # total init r onwards sum
        
        maxS, l, r = total, 0, n - k
        while r < n:
            total += cardPoints[l] - cardPoints[r] # add from start, sub from end
            maxS = max(maxS, total)
            l, r = l + 1, r + 1 # slide the window one position forward
        return maxS


