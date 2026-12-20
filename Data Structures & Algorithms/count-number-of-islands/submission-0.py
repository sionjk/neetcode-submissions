class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #Define the size of the grid we need to traverse
        #Define directions that you can move from a spot
        #Need to use DFS or BFS to identify all the connecting 1s and identify whether they are surrounded by 0s.
        #Use of an additional matrix to store what we visit islands
        
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0
        #Recursive helper function
        def dfs(r, c):
            #If we're out of bounds (Rows and columns) or the space is water, return nothing and move on
            if (r < 0 or c < 0 or r >= ROWS or
                c >= COLS or grid[r][c] == "0"
            ):
                return
            #Valid position in grid and is 1, so we set position to 0 (we visited) and do dfs on valid direction
            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r + dr, c + dc)
        
        #Traverse through each val in grid
        for r in range(ROWS):
            for c in range(COLS):
                #If the val at the grid is a 1, call our dfs and increment islands 
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1

        return islands

            


