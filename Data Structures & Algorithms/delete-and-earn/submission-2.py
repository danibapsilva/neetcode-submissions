class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        earn = Counter()
        for num in nums:
            earn[num] += num

        prev, best = 0, 0   # best up to i-2, best up to i-1
        last = None
        for num in sorted(earn):
            if last == num - 1:
                prev, best = best, max(best, prev + earn[num])
            else:
                prev, best = best, best + earn[num]
            last = num
        return best