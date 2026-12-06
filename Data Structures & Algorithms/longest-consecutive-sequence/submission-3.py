class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        length = 0
        nums = set(nums)
        for num in nums:
            if not nums:
                break 
            if num -1 in nums:
                continue
            end = num
            while end + 1 in nums:
                end+=1
            length = max(length, end - num + 1)
        return length