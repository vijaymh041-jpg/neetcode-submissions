class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        column = len(matrix[0])
        if row == 0:
            return False
        for i in range(row):
            if target<=matrix[i][column-1]:
                for j in range(column-1,-1,-1):
                    if target == matrix[i][j]:
                        return True
        return False

        

        