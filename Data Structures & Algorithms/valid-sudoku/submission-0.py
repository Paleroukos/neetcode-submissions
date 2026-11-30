class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:



        for row in board:
            s=set()
            for i in row:
                if i not in s:
                    if not i==".":
                        s.add(i)
                else: return False
        for column in range(9):
            s=set()
            for i in range(9):
                if board[i][column] not in s:
                    if not board[i][column]==".":
                        s.add(board[i][column])
                else: return False
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                s=set()
                for x in range(i,i+3):
                    for y in range(j,j+3):
                        if board[x][y] not in s:
                            if not board[x][y]==".":
                                s.add(board[x][y])
                        else: return False        

        
                

        return True
