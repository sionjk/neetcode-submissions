# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #Use of a queue, our output will be a list of lists
        result = []
        if root is None:
            return result 
        #Creates a queue with root present
        queue = deque([root])
        
        while queue:
            #Variable for the size of the queue needed and the currentLevel we're traversing
            levelSize = len(queue)
            currentLevel = []
            #Iterates over each node in each level by size
            for i in range(levelSize):
                #Removes root from queue and stores within node 
                node = queue.popleft()
                #Append node val into current level
                currentLevel.append(node.val)
                #If node has a left or right child, append to queue
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            #Append the current level node value(s)
            result.append(currentLevel)

        return result