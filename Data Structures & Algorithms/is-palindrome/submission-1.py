class Solution:
    def isPalindrome(self, s: str) -> bool:
        c = ''.join(filter(str.isalnum, s))
        c = c.lower()
        first = 0
        last = len(c) - 1
        while first < last:
            if c[first] != c[last]:
                return False
            first += 1
            last -= 1
        return True   