**QUESTION**
938. Remove duplicates from sorted DLL
Given the head of a doubly linked list with its values sorted in non-decreasing order. Remove all duplicate occurrences of any value in the list so that only distinct values are present in the list.
Return the head of the modified linked list.

**CONSTRAINTS**
1 <= number of nodes in the linked list <= 105
-104 <= ListNode.val <= 104
Values of nodes are sorted in non-decreasing order.

**CODE**
# Definition of doubly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None, prev=None):
#         self.val = val
#         self.next = next
#         self.prev = prev

class Solution:
    def removeDuplicates(self, head):
        if not head:
            return None
        cur=head
        while cur.next:
            if cur.val==cur.next.val:
                cur.next=cur.next.next
                if cur.next:
                    cur.next.prev=cur
            else:
                cur=cur.next
        return head

**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
