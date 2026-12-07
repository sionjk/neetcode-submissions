class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #Use of a dynamic sliding window algorithm, shrink the left pointer and increment the right pointer
        #Initialize a profit variable, a minimum to store a min price to buy at (will determine when to move left pointer) and a maximum selling price (to calculate profit and move right pointer). 
        n = len(prices)
        #Right pointer needs to be in front of left to create window
        left, right = 0, 1
        #Will store the maximum resulting profit
        maxprofit = 0
        
        #While right pointer hasn't reached the end of the array
        while right < n:
            #Right price is greater than left, so we need to track the profit 
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                #Will continously update for every greater right pointer value 
                maxprofit = max(maxprofit, profit)
            #If left is greater or both values are equal, must set both equal and add 1 to right to ensure the sliding window is kept
            else:
                left = right
            right += 1
        #Will return the maximum profit found after list has been traversed
        return maxprofit


