# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #For edge case of inserting into an empty list
        dummy = ListNode()
        tail = dummy
        #While loop runs while list1 and list2 are not NULL
        while list1 and list2:
            #If the current list1 node is less than the list2 node
            if list1.val < list2.val:
                #Places out current list1 value in dummy/output list
                tail.next = list1
                #Moves onto the next node in list1
                list1 = list1.next
            else: 
                #Same thing as up top, but with list2 instead 
                tail.next = list2
                #Moves onto next node in list2
                list2 = list2.next
            #Tail pointer has to move onto next node everytime 
            tail = tail.next
        #In the case that list1 is longer than list2
        #All the remaining values of list2 are added to our output
        if list1:
            tail.next = list1
        #Same as above comment, but list2 is longer than list2
        elif list2:
            tail.next = list2
        #Returns the head of the merged list, each node has a .next link to the node after it
        return dummy.next