class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        #Define dimensions of matrix (rows and columns) and output array
        m, n = len(matrix), len(matrix[0])
        res = []
        #Recursive dfs helper function, takes in our dimensions and four pointers(remaining rows and columns, current position, direction)
        def dfs(row, col, r, c, dr, dc):
            if row == 0 or col == 0:
                return
            #Update row and column position then append values of position to our output array
            for i in range(col):
                r += dr
                c += dc
                res.append(matrix[r][c])
            #Handles actual travel to make the spiral, row - 1 moves pointers over to next row, dc, -dr handles rotating our pointers 90 degrees
            dfs(col, row - 1, r, c, dc, -dr)
        #Call function with it's initial parameters, but start column pointer at -1 because our loop moves before it appends values
        dfs(m, n, 0, -1, 0, 1)
        return res
            