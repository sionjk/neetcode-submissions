class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #Brainstorming: Need a variable 'area' that is equal to the amount of water a container can store. Since a container can only be two bars we need to use one left pointer and one right pointer.
        n = len(heights)
        l = 0
        r = n - 1 
        maxArea = 0
        
        while l < r:
            w = r - l
            h = min(heights[l], heights[r])
            area = w * h
            maxArea = max(maxArea, area)

            if heights[l] < heights[r]:
                l += 1
            else: 
                r-= 1
        return maxArea