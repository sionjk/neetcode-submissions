# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #Iterative DFS implementation
        stack = []
        curr = root
        #While curr is not null and stack is not empty
        while curr or stack:
            while curr:
                #Adding value to stack and moving curr
                stack.append(curr)
                curr = curr.left
            #Adding value to stack 
            curr = stack.pop()
            k -= 1
            #We have found a match
            if k == 0:
                return curr.val
            #Going to right when needed
            curr = curr.right