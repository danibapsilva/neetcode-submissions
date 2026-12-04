class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        n = len(nums)

        l, r = 0, n - 1
        while l < r:
            middle = l + ((r - l) // 2)
            if middle % 2: # if middle is on an odd index
                middle -= 1 # make it even
            
            if nums[middle] == nums[middle + 1]:
                l = middle + 2 # + 2 to skip both the current element and its valid pair-mate
            else:
                r = middle
        return nums[l]