# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #Want to implement DFS, allows us to recursively call the function to quickly invert each subtree's children.
        #Base Case
        if not root:
            return None
        #Store the value and set to right, then swap the root's children 
        tmp = root.left
        root.left = root.right
        root.right = tmp
        #Recursive call does the same thing for each subtree on left or right
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root