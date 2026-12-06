class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS, countT = {}, {} #Initalize Hashmaps for both strings

        for i in range(len(s)): #Loops over length of s (which is same as t)
            countS[s[i]] = 1 + countS.get(s[i], 0) #Reads each value of the hashmap and adds 1 to the key. Initi
            countT[t[i]] = 1 + countT.get(t[i], 0) #Same as above
        return countS == countT #If equal return true, if not false
