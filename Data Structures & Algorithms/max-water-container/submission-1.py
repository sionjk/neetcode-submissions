class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #Brainstorming: Need a variable 'area' that is equal to the amount of water a container can store. Since a container can only be two bars we need to use one left pointer and one right pointer.
        n = len(heights)
        l = 0
        r = n - 1 
        maxArea = 0
        #Since pointers on the opposite sides 
        while l < r:
            w = r - l
            #Height must be updated to the lower of the two because every distance that is closer will be the same or less height *check blue notebook notes
            h = min(heights[l], heights[r])
            area = w * h
            #Keep updating max area as pointers move in the loop
            maxArea = max(maxArea, area)
            #If and else statements check which pointer height needs to be moved, and continues to iterate
            if heights[l] < heights[r]:
                l += 1
            else: 
                r-= 1
        #Once we have closed out of the loop, return the maxArea
        return maxArea