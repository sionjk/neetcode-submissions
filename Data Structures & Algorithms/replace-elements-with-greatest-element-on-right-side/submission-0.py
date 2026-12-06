class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
    #Create another array which will be our result. Iterate through our initial array and check if the next index is greater than the current index. If yes, change to that value, if no move onto the next index and see and change. If no next values are greater, that index will equal the max of the rest of the array. Once whole list is iterated through, pop the last value and append -1.
        n = len(arr)
        result = [-1] * n
        for i in range(n - 2, -1, -1):
            result[i] = max(arr[i + 1], result[i + 1])
        return result

