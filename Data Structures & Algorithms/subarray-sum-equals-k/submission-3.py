class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSums = defaultdict(int)
        prefixSums[0] = 1

        res = curr = 0
        for num in nums:
            curr += num
            need = curr - k
            res += prefixSums[need]

            prefixSums[curr] += 1
        return res
        

        # INIT       : curr = 0, res = 0, prefixSums = {0: 1} 
        # ITER 1 (2) : curr = 2, res = 1, prefixSums = {0: 1, 2: 1}
        # ITER 2 (-1): curr = 1, res = 1, prefixSums = {0: 1, 2: 1, 1: 1}
        # ITER 3 (1) : curr = 2, res = 2, prefixSums = {0: 1, 2: 2, 1: 1}
        # ITER 4 (2) : curr = 4, res = 4, prefixSums = {0: 1, 2: 2, 1: 1, 4: 1}
