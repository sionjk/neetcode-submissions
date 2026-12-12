# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #Root and subroot don't have to be the same, as long as they are both not null, or one of the other is not null, We check the other nodes.
        #Use DFS to traverse through both trees. Must check all nodes for root and subroot, BUT. At the end, we don't need to check if the values of our roots are equal. We only need to check the the subtree of our full tree includes subroot (with no added children)
        #Base case for when subRoot tree is empty or our root tree is empty
        if not subRoot:
            return True
        if not root:
            return False
        #Checks if both of the trees are the same using helper function
        if self.sameTree(root, subRoot):
            return True
        #Calls itself to check if subRoot is a subtree of the left or right subtree of the main root tree
        return (self.isSubtree(root.left, subRoot)) or self.isSubtree(root.right, subRoot)
    
    #Helps check if a subtree is the same as the subRoot tree
    def sameTree(self, root, subRoot):
        if not root and not subRoot:
            return True
        #Check if the nodes and values are the same for both left and right children 
        if root and subRoot and root.val == subRoot.val:
            return (self.sameTree(root.left, subRoot.left)) and self.sameTree(root.right, subRoot.right)
        return False