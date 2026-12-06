class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        topK = {}
        for num in nums:
            topK[num] = topK.get(num,0) + 1
        
        ranked = sorted(topK, key=topK.get, reverse=True)
        return ranked[:k]
            
            

