# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        #Traverse through tree and store all the resulting values. After all values are stored, convert into bits and store each bit within a single string. We would then do the oppostie for the next function. 
        result = []
        #Recursive helper function
        def dfs (node):
            #Handles NULL values
            if not node:
                result.append("N")
                return
            #Appends each node val into result as a string
            result.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        #Calls function on root if there are no more values. Appends to result string
        dfs(root)
        return ",".join(result)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        #Seperating all the deserialized values
        vals = data.split(",")
        #Initializes the first node at the 0th index
        self.i = 0
        #Recursive helper function to build the binary tree
        def dfs():
            #If val is N/NULL then we increment self.i and return None
            if vals[self.i] == "N":
                self.i += 1
                return None
            #Creating a node using the value at self.i
            node = TreeNode(int(vals[self.i]))
            self.i += 1
            #Building left and right subtrees
            node.left = dfs()
            node.right = dfs()
            return node
        #Return root
        return dfs()
        