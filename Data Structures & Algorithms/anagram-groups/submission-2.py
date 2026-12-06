class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #Mapping charCount to List of Anagrams

        for s in strs:
            count = [0] * 26 #a-z alphabetic array

            for c in s:
                count[ord(c) - ord("a")] += 1
            res[tuple(count)].append(s) #Lists cannot be keys so convert to tuple and append the specific string s 
            #Groups anagrams with specific count together

        return list(res.values())

            
            



        #Similar to valid anagrams, use hashmap to store frequency of characters to make sure they are anagrams,
        #Could return sublists by length 