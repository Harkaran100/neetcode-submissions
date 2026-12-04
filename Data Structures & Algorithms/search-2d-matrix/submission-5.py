class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowLen = len(matrix)
        colLen = len(matrix[0])
        for row in range(rowLen):
            for col in range(colLen):
                if matrix[row][col] == target:
                    return True
        return False
        