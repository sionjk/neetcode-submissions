# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        #Two pointers for preorder and inorder index
        preIndex = inIndex = 0
        #Recursive function which build left and right subtrees until limit
        def dfs(limit):
            #Makes it so that both indexes are changed in an outer scope but not globally
            nonlocal preIndex, inIndex
            #No more nodes, return null
            if preIndex >= len(preorder):
                return None
            #Subtree complete, return Null
            if inorder[inIndex] == limit:
                inIndex += 1
                return None
            #Create the root node with the preorder and preindex
            root = TreeNode(preorder[preIndex])
            preIndex += 1
            root.left = dfs(root.val)
            root.right = dfs(limit)
            return root
        return dfs(float('inf'))



          