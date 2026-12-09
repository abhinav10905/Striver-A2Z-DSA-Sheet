**QUESTION**
769. Length of loop in LL
Given the head of a singly linked list, find the length of the loop in the linked list if it exists. Return the length of the loop if it exists; otherwise, return 0.
A loop exists in a linked list if some node in the list can be reached again by continuously following the next pointer. Internally, pos is used to denote the index (0-based) of the node from where the loop starts.
Note that pos is not passed as a parameter.

**CONSTRAINTS**
0 <= number of nodes in the cycle <= 105
0 <= ListNode.val <= 104
pos is -1 or a valid index in the linked list

**CODE**
# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def findLengthOfLoop(self, head):
        slow=head
        fast=head
        c=1
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
            if fast==slow:
                cur=slow.next
                while slow!=cur:
                    c+=1
                    cur=cur.next
                return c
        return 0

**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
