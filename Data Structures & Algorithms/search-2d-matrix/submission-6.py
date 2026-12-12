class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        column = len(matrix[0])
        if row == 1 and column == 1:
            if target == matrix[0][0]:
                return True
            else:
                return False

        for i in range(row):
            mid = (column-1)//2
            if target <= matrix[i][column-1]:
                if target >= matrix[i][mid]:
                    for j in range(mid,column-1):
                        if target == matrix[i][j]:
                            return True
                else:
                    # if target <= matrix[i][mid]:
                        for j in range(0,mid):
                            if target == matrix[i][j]:
                                return True

            
        return False

        

        