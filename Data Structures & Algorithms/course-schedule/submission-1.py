class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #Easier to think about when visualizing as a graph (draw picture on paper or whiteboard).
        #Adjacency List
        preMap = { i:[] for i in range(numCourses)}
        #Courses as keys, prereqs as values
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        #Need a set to determine if there is a cycle
        visitSet = set()
        #DFS recursive function
        def dfs(crs):
            #Duplicate crs, return false
            if crs in visitSet:
                return False
            #No prereqs, return true
            if preMap[crs] == []:
                return True
            visitSet.add(crs)
            #Recursively DFS prequisites
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            #After processing prereqs, remove course from set and set it's prereqs to an empty list
            visitSet.remove(crs)
            preMap[crs] = []
            return True
        #Running recursive function for each course needed
        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True