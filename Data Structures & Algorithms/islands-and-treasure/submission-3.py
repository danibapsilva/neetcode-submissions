class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        DIRECTIONS = {(1, 0), (-1, 0), (0, 1), (0, -1)}
        ROWS, COLS = len(grid), len(grid[0])
        TREASURE, WATER, INF = 0, -1, 2147483647

        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == TREASURE:
                    q.append((r, c))

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in DIRECTIONS:
                    nr, nc = r + dr, c + dc
                    nextDist = grid[r][c] + 1
                    if (
                        not 0 <= nr < ROWS or
                        not 0 <= nc < COLS or
                        grid[nr][nc] == WATER or
                        grid[nr][nc] <= nextDist
                    ):
                        continue
                    grid[nr][nc] = nextDist
                    q.append((nr, nc))
        