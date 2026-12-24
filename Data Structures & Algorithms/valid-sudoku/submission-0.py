class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # check rows
        for rows in board:
            hashset = set()
            for cell in rows:
                if cell == ".":
                    continue
                
                if cell in hashset:
                    return False

                hashset.add(cell)

        # check columns
        for col in range(len(board)):
            hashset = set()
            for row in range(len(board)):
                if board[row][col] == ".":
                    continue

                if board[row][col] in hashset:
                    return False
                
                hashset.add(board[row][col])
                
        # check sub-boxes
        for row in range(0, len(board), 3):
            for col in range(0, len(board), 3):
                hashset = set()
                for r in range(row, row + 3):
                    for c in range(col, col + 3):
                        if board[r][c] == ".":
                            continue
                        
                        if board[r][c] in hashset:
                            return False
                        
                        hashset.add(board[r][c])
        
        return True

        