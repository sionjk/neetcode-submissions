class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #Shrink the window when number of replacements exceeds k. Result will be maximum window size observed at each iteration. 
        #Characters that aren't the most frequent are the ones we need to replace , so track frequency of each char and max frequency
        #Create a hashmap to track frequency
        count = {}
        #Result
        res = 0
        #Left pointer and max frequency
        l = 0
        maxf = 0
        #Moving right pointer
        for r in range(len(s)):
            #Storing the char frequency
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]])
            #While the window is not valid, window greater than k
            while (r - l + 1) - maxf > k:
                #Shift left pointer 
                count[s[l]] -= 1
                l += 1
            #Set our result to either itself, or the size of the window
            res = max(res, r - l + 1)

        return res