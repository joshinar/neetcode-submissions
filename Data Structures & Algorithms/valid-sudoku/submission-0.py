class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows={}
        cols={}
        squares={}

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val ==".":
                    continue
                sq=(r // 3, c // 3)
                if r not in rows:
                    rows[r]=[]
                if c not in cols:
                    cols[c]=[]
                if sq not in squares:
                    squares[sq]=[]
                if val in rows[r] or val in cols[c] or val in squares[sq]:
                    return False
                rows[r].append(val)
                cols[c].append(val)
                squares[sq].append(val)
        return True


        