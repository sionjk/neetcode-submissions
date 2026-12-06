class Solution:
    #Brainstorming: Iterate through a list of strings and place every str within the new array.
    def encode(self, strs: List[str]) -> str:
        res = [] 
        #Str by str
        for s in strs:
            #Appending length of the str at beginning of res
            #Decides how many char to read after delimiter
            res.append(str(len(s)))
            #Appending delimiter to know when to read str
            res.append('#')
            #Appending specific str itself
            res.append(s)
        #Returns res seperate str arr values as a single string
        return "".join(res)
        

    #Visual: In this second section str would be "Hello World" which we need to be -> "Hello", "World"
    #Brainstorming: Turn str into a str array and then iterate over each value, placing into a list of str
    def decode(self, s: str) -> List[str]:
        res = []
        #Works as a counter 
        i = 0
        #While i in bounds, read character by character 
        while i < len(s):
            #2nd pointer
            j = i
            #Pound character is the beginning 
            #Still at integer char so we increment by 1
            while s[j] != '#':
                j += 1
            #Calculates length of our str, must be in int format
            #Have value of j, length var tells us how many
            #char we have to read after j to get to end of str
            length = int(s[i:j])
            #Gives us the entire string 
            i = j + 1
            j = i + length
            #Appends to result 
            res.append(s[i:j])
            #Beginning of next string or ending of string
            i = j 
        
        return res