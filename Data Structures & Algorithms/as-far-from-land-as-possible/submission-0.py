from collections import deque

class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        DIRECTIONS = {(1, 0), (-1, 0), (0, 1), (0, -1)}
        ROWS = COLS = len(grid)
        WATER, LAND = 0, 1

        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == LAND:
                    q.append((r, c))
        
        if not q or len(q) == ROWS * COLS:
            return -1
        
        maxD = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc = r + dr, c + dc
                    if (
                        not 0 <= nr < ROWS or
                        not 0 <= nc < COLS or
                        grid[nr][nc] != WATER
                    ):
                        continue
                    q.append((nr, nc))
                    dist = grid[nr][nc] = grid[r][c] + 1
                    maxD = max(maxD, dist)
        return maxD - 1
                     
