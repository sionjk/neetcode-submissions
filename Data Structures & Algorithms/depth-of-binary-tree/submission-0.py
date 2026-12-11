# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #No stack needed because we are not storing any values, all we need is a base case for our recursive function
        if root is None:
            return 0
        tmp = root
        leftDepth = self.maxDepth(tmp.left)
        rightDepth = self.maxDepth(tmp.right)
        return max(leftDepth, rightDepth) + 1
        