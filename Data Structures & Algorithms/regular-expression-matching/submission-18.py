class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        n, m = len(s), len(p)

        dp = {}
        def dfs(i: int, j: int) -> bool:
            if j == m:
                return i == n
            if (i, j) in dp:
                return dp[(i, j)]
            
            isMatched = i < n and (s[i] == p[j] or p[j] == '.')
            if j + 1 < m and p[j + 1] == '*':
                dp[(i, j)] = (
                    dfs(i, j + 2) or
                    isMatched and dfs(i + 1, j)
                )
                return dp[(i, j)]
            
            if isMatched:
                dp[(i, j)] = dfs(i + 1, j + 1)
                return dp[(i, j)]
            
            dp[(i, j)] = False
            return dp[(i, j)]
            

        return dfs(0, 0)
        # what is time/space comp