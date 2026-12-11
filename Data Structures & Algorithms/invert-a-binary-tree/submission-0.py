# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #Implement BFS, store the left nodes into a queue and overwrite right node (from parent) with left node (from parent). From there, We get the children of 2 in the queue and move over to the right child of 1 (which is now 2). Dequeue the left levels onto the right levels nodes. Enqueue right nodes before, then move over left values.
        if not root:
            return None

        tmp = root.left
        root.left = root.right
        root.right = tmp
        self.invertTree(root.left)
        self.invertTree(root.right)
        
        return root