# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #Slow & fast pointer, fast will iterate through the end of the list and give us the length. Length will be used to calculate how many steps the slow pointer must move to remove the specific node 
        #Dummy variable so we can easily track what nodes to change, a fast pointer and a length variable intialized
        dummy = ListNode(0)
        dummy.next = head

        fast = head
        length = 0
        #Calculates length of the linked list
        while fast:
            length += 1
            fast = fast.next
        #Slow pointer is the head of the Linked List
        slow = dummy
        steps = length - n 
        #Moves our slow pointer to the node right before the one we want to delete
        for i in range(steps):
            slow = slow.next
        #Effectively removes the specific node 
        slow.next = slow.next.next
        #Returns the head of the linked list
        return dummy.next

                
                
