**QUESTION**
1039. Search in Linked List
You are given the head of a singly linked list and an integer key.
Return true if the key exists in the linked list, otherwise return false.

**CONSTRAINTS**
The number of nodes in the linked list is in the range 1 <= n <= 10⁵.
The value of each node is in the range 1 <= Node.val <= 10⁵.
1 <= key <= 10⁵
                                           
**CODE**
"""
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
"""
        
class Solution:
    def searchKey(self, head, key):
        # Your code goes here
        cur=head
        while cur!=None:
            if cur.val==key:
                return True
            cur=cur.next
        return False                                          
                                           
**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
