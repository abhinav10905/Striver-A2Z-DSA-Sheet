**QUESTION**
980. Insert node before head in Doubly Linked List
Given the head of a doubly linked list and an integer X, insert a node with value X before the head of the linked list and return the head of the modified list.

**CONSTRAINTS**
n == Number of nodes in the Linked List
1 <= n <= 100
0 <= ListNode.val <= 100
0 <= X <= 100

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
    def insertBeforeHead(self, head: ListNode, X: int) -> ListNode:
        # Your code goes here
        new_node=ListNode(X)
        new_node.next=head
        if head:
            head.prev=new_node
        return new_node

