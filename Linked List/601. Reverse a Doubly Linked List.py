**QUESTION**
601. Reverse a Doubly Linked List
You are given the head of a doubly linked list.
Reverse the list in-place and return the new head of the reversed list.

**CONSTRAINTS**
1 <= number of nodes <= 106
0 <= node.val <= 104

**CODE**
# class ListNode:
#     def __init__(self, data):
#         self.data = data
#         self.prev = None
#         self.next = None

class Solution:
    def reverseDLL(self, head):
        # Your code goes here
        cur=head
        while cur:
            temp=cur.next
            cur.next=cur.prev
            cur.prev=temp
            cur=cur.prev
        while head.prev!=None:
            head=head.prev
        return head

**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
