# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        #Base case would be that the tree is not NULL/Empty
        curr = root
        #While root node is not Null
        while curr:
            #Check if p and q val are greater than current, if so, they are both in the right subtree, so we move current right
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
            #Check if p and q val are lower than current, if so, they are both in the left subtree, so we move current left
            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left
            #We have found the lowest ancestor
            else:
                return curr
        
            