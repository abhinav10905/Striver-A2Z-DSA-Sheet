**QUESTION**
998. Find the length of the Linked List
You are given the head of a singly linked list. Your task is to return the number of nodes in the linked list.

**CONSTRAINTS**
0 <= number of nodes in the Linked List <= 105
0 <= ListNode.val <= 104

**CODE**
class Solution:
    def getLength(self, head):
        # Your code goes here
        c=0
        nex=head
        while nex!=None:
            c+=1
            nex=nex.next
        return c

**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
