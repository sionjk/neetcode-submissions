# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #Working with a singly linked list, there are no prev values. Have a while loop that executes while the head of the linked list is not the last value, I will go node-by-node and change the values.
        prev, curr = None, head

        while curr: 
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return prev