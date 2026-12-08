class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #Dynamic sliding window, no set length of window but we have a condition. The condition is that the next character iterated over within the str is NOT within our sliding window. We would use two pointers to track this window. 
        #The left pointer is the start of our window, the right is the end. Whenever the right pointer encounters a duplicate, we can store the length of our substring and increment the left. We could use an array to store each substring length and then return the maximum of these substrings.
        left, length = 0, 0
        window = set()

        for right, char in enumerate(s):
            while char in window:
                window.remove(s[left])
                left += 1
            window.add(char)
            length = max(length, right-left + 1)   
        return length
