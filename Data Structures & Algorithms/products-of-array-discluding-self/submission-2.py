class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums) 
        prefixMult = [0] * n

        Mult = 1
        for i in range(n):
            prefixMult[i] = Mult
            Mult*=nums[i]

        Mult = 1
        for i in range(n-1, -1, -1):
            prefixMult[i] *= Mult
            Mult*=nums[i]

        return prefixMult
            
