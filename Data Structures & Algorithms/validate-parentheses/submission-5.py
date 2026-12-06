class Solution:
    def isValid(self, s: str) -> bool:
    #Create a stack and a loop to read each character within a string
    #Read each character and use if statements to either append, pop, or exit loop entirely
    #Visualize: s = ([) validStr = ([), if we read that another char is placed before the closing, exit out and return false
    #If we read that the order is wrong, but there is a closing, return false   #Stack
        validStr = []
        #Dictionary to map each bracket/parentheses
        clopen = {")" : "(", "]" : "[", "}" : "{"}
        #Iterate through each character
        for c in s:
            #checks if a character is a closing parentheses ( each key is a closing parentheses)
            if len(s) % 2 != 0:
                return False 
            if c in clopen:
                #Checks if stack is not empty, top of the stack, and   value of stack is matching open parentheses
                if validStr and validStr[-1] == clopen[c]:
                    validStr.pop()
                #Parentheses don't match or stack is empty 
                else: 
                    return False
            else:
                #Appends the char if it's not a closing parentheses
                #then moves on to the next char in the for loop
                validStr.append(c)
        #Will either return false or true depending on test case
        return not validStr
            