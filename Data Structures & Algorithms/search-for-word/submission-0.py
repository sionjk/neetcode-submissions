class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        #We need to store the length of our word. Create an output string/list as well to check if it matches. DFS traversal
        #Get dimensions of the board instantly. Good setup for problems
        ROWS, COLS = len(board), len(board[0])
        #Cannot revisit positions, use set
        path = set()
        #Good setup, use nested function to traverse for these problems
        def dfs(r, c, i):
            #We have found the word
            if i == len(word):
                return True
            #Edge cases (Ex. row less than 0, visiting duplicate path)
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or word[i] != board[r][c] or (r,c) in path):
                return False
            #Passed edge cases so add to set and continue dfs
            path.add((r, c)) 
            #Adding 1 because we found our char, so move on (r or c.)
            res = (dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1))
            #Remove the position we traversed (from set)
            path.remove((r, c))
            return res
        #Go through every single position in grid, run depth first search, passing in rows and columns 
        for r in range(ROWS):
            for c in range(COLS):
                #If dfs ever returns true, can immediately return true for traversal
                if dfs(r, c, 0):
                    return True
        #DFS function never returns true, output is false
        return False

