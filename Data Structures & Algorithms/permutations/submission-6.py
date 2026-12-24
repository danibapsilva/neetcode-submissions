class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res, permutation, picked = [], [], [False] * n

        def backtrack():
            if len(permutation) == n:
                res.append(permutation.copy())
                return
            
            for child in range(n):
                if picked[child]:
                    continue
                picked[child] = True
                permutation.append(nums[child])

                backtrack()

                picked[child] = False
                permutation.pop()
        
        backtrack()
        return res