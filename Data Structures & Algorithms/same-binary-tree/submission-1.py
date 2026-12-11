# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #Use DFS (Preorder Traversal) for both trees. Can use recursion to call the function on each left and right child. Need to compare both values and whether a specific node is null corresponding to each tree.
        #3 recursive base cases to make sure trees are even
        if p is None and q is None:
            return True 
        
        if p is None and q is not None:
            return False
            
        if p is not None and q is None:
            return False
        #Recursive call for each child of the root
        self.isSameTree(p.left, q.left)
        self.isSameTree(p.right, q.right)
        #The VALUES need to be the same for the root, AND the recursive calls need to be true
        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)