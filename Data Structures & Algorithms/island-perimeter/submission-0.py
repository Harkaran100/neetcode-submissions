class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # 1 is land 0 is water
        perimeter = 0
        visited = set()

        def dfs(row,col):
            nonlocal perimeter
            #base cases
            if (row,col) in visited:
                return
            if row < 0 or row >= len(grid) or col >= len(grid[0]) or col < 0:
                perimeter += 1
                return
            if grid[row][col] == 0:
                perimeter += 1
                return

            visited.add((row,col))

            dfs(row - 1,col)
            dfs(row + 1,col)
            dfs(row,col - 1)
            dfs(row,col + 1)

            return




        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    dfs(row,col)
                    return perimeter
        

        # everytume it water or out of bounds add to permiter
        