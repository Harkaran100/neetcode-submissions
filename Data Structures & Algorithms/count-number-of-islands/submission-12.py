class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        seenLand = set()
        # need a seen land set of coordinates
        # thinking of going through grid of 1 and not in seen increment island count and traverse

        def dfs(row,col):
            # base cases
            # row validity
            if (row < 0) or row > len(grid) -1:
                return
            # col validity
            if (col < 0) or col > len(grid[0]) -1:
                return
            if (row,col) in seenLand:
                return
            if grid[row][col] == "0":
                return
            # add coordinate to seen set
            seenLand.add((row,col))

            # dfs
            dfs(row -1, col)
            dfs(row + 1,col)
            dfs(row,col - 1)
            dfs(row,col + 1)

            return

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and (row,col) not in seenLand:
                    islands += 1
                    dfs(row,col)
        return islands




