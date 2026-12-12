class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        freqSums = defaultdict(int)
        for num in nums:
            freqSums[num] += num # EX: four 3's = 3: 12 as value
        
        nums = sorted(list(set(nums)))
        n = len(nums)

        if n == 1:
            return freqSums[nums[0]]
        
        dp = [0] * n
        dp[0], dp[1] = (
            freqSums[nums[0]],
            max(freqSums[nums[0]], freqSums[nums[1]]) if nums[0] == nums[1] - 1 else freqSums[nums[0]] + freqSums[nums[1]]
        )

        for i in range(2, n):
            dp[i] = dp[i - 1] + freqSums[nums[i]]
            if nums[i - 1] == nums[i] - 1:
                dp[i] = max(dp[i - 2] + freqSums[nums[i]], dp[i - 1])
        
        return dp[-1]
        
            