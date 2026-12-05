class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # 0 is empty
        # 1 is fresh
        # 2 is rotten
        #fresh only turns rotten if right next to it

        # return min number of minues until all rotten
        # if impossibble return - 1

        # if multi fruits can we roten and in this we need bfs from roten
        # we need to start multi bfs at once

        # so im thinking first going through rxc and putting all rotten in a deque to start at same time

        queue = deque()
        visited = set()
        minutes = -1
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    queue.append((row,col))
                    visited.add((row,col))
        while queue:
            level = len(queue)
            print('level',level)
            for i in range(level):
                rotten = queue.popleft()
                rowRotten = rotten[0]
                colRotten = rotten[1]
                
                # left
                if (0 <= colRotten - 1 < len(grid[0])) and((rowRotten,colRotten - 1) not in visited) and (grid[rowRotten][colRotten - 1] == 1):
                    queue.append((rowRotten,colRotten - 1))
                    visited.add((rowRotten,colRotten - 1))
                
                # right
                if (0 <= colRotten + 1< len(grid[0])) and((rowRotten,colRotten + 1) not in visited) and (grid[rowRotten][colRotten + 1] == 1):
                    queue.append((rowRotten,colRotten + 1))
                    visited.add((rowRotten,colRotten + 1))
                
                # down
                if (0 <= rowRotten - 1 < len(grid)) and((rowRotten - 1,colRotten) not in visited) and (grid[rowRotten - 1][colRotten] == 1):
                    queue.append((rowRotten - 1,colRotten))
                    visited.add((rowRotten - 1,colRotten))
                
                # up
                if (0 <= rowRotten + 1 < len(grid)) and((rowRotten + 1,colRotten) not in visited) and (grid[rowRotten + 1][colRotten] == 1):
                    queue.append((rowRotten + 1,colRotten))
                    visited.add((rowRotten + 1,colRotten))

            minutes += 1



        
        # check for any non rotten
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1 and (row,col) not in visited:
                    print(row,col)
                    print(minutes)
                    return -1
        return max(0,minutes)

                






