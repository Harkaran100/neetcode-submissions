class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        leftRow = 0
        rightRow = len(matrix) -1
        rowLocation = None
        while rightRow >= leftRow:
            midRow = (leftRow + rightRow) // 2

            # check if in midRow
            if matrix[midRow][0] <= target <= matrix[midRow][-1]:
                rowLocation = midRow
                break
            elif target > matrix[midRow][-1]:
                leftRow = midRow + 1
            else:
                rightRow = midRow - 1

        if rowLocation is None: # no possibilty
            return False
        print(rowLocation)
        # search the correct row
        leftCol = 0
        rightCol = len(matrix[0]) -1

        while rightCol >= leftCol:
            mid = (rightCol + leftCol) // 2
            if matrix[rowLocation][mid] == target:
                return True
            elif matrix[rowLocation][mid] > target:
                rightCol = mid -1
            else:
                leftCol = mid + 1
        return False
            


        



        # 2 binary searches first to identfiy correct row
        