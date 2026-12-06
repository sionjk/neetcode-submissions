class Solution:
    def isPalindrome(self, s: str) -> bool:
        #New str to ignore non alpha num char and convert to lowercase
        c = ''.join(filter(str.isalnum, s))
        c = c.lower()
        #Initialize two pointers, first starts at the 0th index,last    starts at the last index
        first = 0
        last = len(c) - 1
        #Loop makes sure the left index is still to the left (less than last) 
        while first < last:
            #Char != equal? First check to return false and exit
            if c[first] != c[last]:
                return False
            #Increment and decrement both pointers for next index
            first += 1
            last -= 1
        #Since loop has not returned False, s is a palindrome
        return True   