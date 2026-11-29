class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        DIRECTIONS = {(1, 0), (-1, 0), (0, 1), (0, -1)}
        ROWS, COLS = len(matrix), len(matrix[0])

        dp = {}
        def dfs(r: int, c: int) -> int:
            if (r, c) in dp:
                return dp[(r, c)]
            
            res = 1
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if (
                    not 0 <= nr < ROWS or
                    not 0 <= nc < COLS or
                    matrix[nr][nc] <= matrix[r][c]
                ):
                    continue
                res = max(res, 1 + dfs(nr, nc))
                dp[(r, c)] = res
            return res 

        LIP = 0
        for r in range(ROWS):
            for c in range(COLS):
                LIP = max(LIP, dfs(r, c))
        return LIP