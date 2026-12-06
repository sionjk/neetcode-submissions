# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #Every node will have a partner, left pointer and right pointer
        #Can use a stack to know when to move each pointer 
        #Check if left pointer's node is matched with the right pointers node  
        slow, fast = head, head.next
        #While fast has not traversed the entire list, find middle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        #Variables which iterate over 2nd portion of list
        second = slow.next
        prev = slow.next = None
        #Reverses second portion of the list
        while second: 
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        #Merge two halves of list 
        first, second = head, prev
        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2

