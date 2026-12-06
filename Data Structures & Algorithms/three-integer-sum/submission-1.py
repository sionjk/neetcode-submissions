class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
    #Brainstorming: Create a variable intialized at 0 as our target
    #Sorting the array helps us eliminate duplicates 
    #By using two pointers we can have our current index, a left pointer 1 more than our index, and our right pointer as our end point of the array  
    #Sum > 0 shift right pointer, sum < 0 move left pointer

        result = []
        nums.sort()
        for i, a in enumerate(nums):
            if i > 0 and a == nums[i -1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                threeSum = a + nums[left] + nums[right]
                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1
                else:
                    result.append([a, nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        return result