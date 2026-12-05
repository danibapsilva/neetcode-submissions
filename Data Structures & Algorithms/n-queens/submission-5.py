class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ROWS = COLS = n
        cols, posDiags, negDiags = set(), set(), set()

        res, positions = [], []
        def backtrack(row: int) -> None:
            if row == ROWS:
                res.append(positions.copy())
                return
            
            for col in range(COLS):
                if col in cols or col + row in posDiags or col - row in negDiags:
                    continue

                placement = '.' * COLS
                placement = placement[:col] + 'Q' + placement[col + 1:]

                cols.add(col)
                posDiags.add(col + row)
                negDiags.add(col - row)
                positions.append(placement)

                backtrack(row + 1)
                
                cols.remove(col)
                posDiags.remove(col + row)
                negDiags.remove(col - row)
                positions.pop()
        
        backtrack(0)
        return res
