class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #Dynamic sliding window, no set length of window but we have a condition. The condition is that the next character iterated over within the str is NOT within our sliding window. We would use two pointers to track this window. 
        #The left pointer is the start of our window, the right is the end. Whenever the right pointer encounters a duplicate, we can store the length of our substring and increment the left. We could use an array to store each substring length and then return the maximum of these substrings.
        #Initialize a set and pointers needed to calculate length
        left, length = 0, 0
        window = set()
        #Moves right pointer one by one and checks character
        for right, char in enumerate(s):
            #While a specific char is in our set, remove it and check the next one 
            while char in window:
                window.remove(s[left])
                left += 1
            #If char is not in window add it to our set and calculate max length
            window.add(char)
            length = max(length, right-left + 1)   
        return length
