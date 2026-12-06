class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sum1 = 0
        sum2 = 0
        sort1 = "".join(sorted(s))
        sort2 = "".join(sorted(t))
        for char in s: 
            if char.isalpha():
                letterpos = ord(char) - 96
                sum1 += letterpos 
        for char in t: 
            if char.isalpha():
                letterpos2 = ord(char) - 96
                sum2 += letterpos2
        if sum1 == sum2 and sort1 == sort2:
            return True 
        else:
            return False