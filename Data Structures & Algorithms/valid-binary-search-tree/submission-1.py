# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        #Use DFS and recursion. Include an interval for the max value a node is allowed to be for the left tree. Need a minimum value for the right side.
        #Helper function which does the recursive work
        def valid(node, left, right):
            #Base case, node is not NULL
            if node is None:
                return True
            #Left and right nodes from root are valid for BST
            if not (left < node.val < right):
                return False 
            #Recursively call the function for left and right subtrees
            return valid(node.left, left, node.val) and valid(node.right, node.val, right)
        #Recursive call to validate each node is within the boundaries
        return valid(root, float("-inf"), float("inf"))
            
        
