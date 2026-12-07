class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #Use of a dynamic sliding window algorithm, shrink the left pointer and increment the right pointer
        #Initialize a profit variable, a minimum to store a min price to buy at (will determine when to move left pointer) and a maximum selling price (to calculate profit and move right pointer). 
        n = len(prices)
        #Right pointer needs to be in front of left to create window
        left, right = 0, 1
        #Will store the maximum resulting profit
        maxprofit = 0
        
        
        while right < n:
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                maxprofit = max(maxprofit, profit)
            else:
                left = right
            right += 1
        return maxprofit


