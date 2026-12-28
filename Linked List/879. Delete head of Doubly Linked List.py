**QUESTION**
879. Delete head of Doubly Linked List
Given the head of a doubly linked list, remove the node at the head of the linked list and return the head of the modified list.
The head is the first node of the linked list.

**CONSTRAINTS**
n == Number of nodes in the linked list
1 <= n <= 100
0 <= ListNode.data <= 100

**CODE**
"""
# Definition for a Node.
class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next
"""

class Solution:
    def deleteHead(self, head: ListNode) -> ListNode:
        # Your code goes here
        if head.next==None:
            return None
        head=head.next
        head.prev=None
        return head

**ABOUT MY CODE**
Time:- O(1)
Space:- O(1)
Approach:- Linked List
