class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS = COLS = 9
        cols, rows, squares = defaultdict(set), defaultdict(set), defaultdict(set)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == '.':
                    continue
                num = board[r][c]
                if (
                    num in rows[r] or
                    num in cols[c] or
                    num in squares[(r // 3, c // 3)]
                ):
                    return False
                rows[r].add(num)
                cols[c].add(num)
                squares[(r // 3, c // 3)].add(num)
        return True