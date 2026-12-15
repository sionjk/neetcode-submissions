# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        #Use recursive DFS for calling function on both left and right subtrees. Need to store a local max and a global max variable for each verified subtree. Since tree will never be empty, do not need to check for NULL values. Must calculate the path sum of subtrees. When traversing, intialize variable to add node values.
        #At the start our root is always our global max, since it's the first val.
        globalMax = root.val

        # Recursive DFS helper function
        def dfs(node):
            #If the current node is NULL, return 0
            nonlocal globalMax
            if not node:
                return 0

            # Recursively get path sums of left and right subtrees
            # Use max(..., 0) to ignore subtrees with negative sums
            leftMax = max(dfs(node.left), 0)
            rightMax = max(dfs(node.right), 0)

            #Local max: path arching through the current node
            localMax = node.val + leftMax + rightMax

            #Update globalMax
            globalMax = max(globalMax, localMax)

            #Return the best single branch to the parent node
            return node.val + max(leftMax, rightMax)
        #If there is a single node, we simply call the recursive helper function on the root and return the globalMax. Don't have to do anything extra
        dfs(root)
        return globalMax