class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        column = len(matrix[0])
        if row == 1 and column == 1:
            if matrix[row-1][column-1] == target:
                return True
        
        elif row == 1 and column==2:
            if matrix[row-1][0]==target or matrix[row-1][1]:
                return True
                
        elif row == 1 and column>2:
            mid = column//2
            if target == matrix[row-1][mid]:
                for i in range(mid, column):
                    if target == matrix[row-1][i]:
                        return True
            else:
                for i in range(0,mid):
                    if target == matrix[row-1][i]:
                        return True


        else:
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

        

        