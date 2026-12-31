**QUESTION**
1011. Delete all occurrences of a key in DLL
Given the head of a doubly linked list and an integer target. Delete all nodes in the linked list with the value target and return the head of the modified linked list.

**CONSTRAINTS**
0 <= number of nodes in the linked list <= 105
-104 <= ListNode.val <= 104
-104 <= target <= 104

**CODE**
# Definition of doubly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None, prev=None):
#         self.val = val
#         self.next = next
#         self.prev = prev

class Solution:
    def deleteAllOccurrences(self, head, target):
        cur=head
        while cur:
            if cur.val==target:
                if cur.prev:
                    cur.prev.next=cur.next
                else:
                    head=cur.next
                if cur.next:
                    cur.next.prev=cur.prev
            cur=cur.next
        return head

**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
