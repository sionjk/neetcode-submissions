class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #Output array
        result = []
        nums.sort()
        #Recursive function
        def backtracking(i, cur, total):
            if total == target:
                #Create a copy of the current array (so no change)
                result.append(cur.copy())
                return 
            #Checking each index of nums from 0
            for j in range(i, len(nums)):
                #Greater than target, so return nothing 
                if total + nums[j] > target:
                    return
                #Append the index to cur, recursively call, and pop
                cur.append(nums[j])
                backtracking(j, cur, total + nums[j])
                cur.pop()
        #Call function from the "root" of the list
        backtracking(0, [], 0)
        return result
