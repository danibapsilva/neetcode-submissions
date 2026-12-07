class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1
        
        res = odd = 0
        for num in nums:
            odd += num % 2
            if odd >= k:
                res += prefix[odd - k]
            prefix[odd] += 1
        return res
