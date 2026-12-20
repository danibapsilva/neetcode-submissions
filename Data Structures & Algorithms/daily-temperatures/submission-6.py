class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n, stack = len(temperatures), [] # (i, temp)

        res = [0] * n
        for indx, temperature in enumerate(temperatures):
            while stack and stack[-1][1] < temperature:
                i, _ = stack.pop()
                res[i] = indx - i
            stack.append((indx, temperature))
        return res