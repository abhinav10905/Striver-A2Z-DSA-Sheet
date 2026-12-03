**QUESTION**
876. Middle of the Linked List
Given the head of a singly linked list, return the middle node of the linked list.
If there are two middle nodes, return the second middle node.

**CONSTRAINTS**
The number of nodes in the list is in the range [1, 100].
1 <= Node.val <= 100

**CODE**
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        cur=head
        l=[]
        while cur!=None:
            l.append(cur)
            cur=cur.next
        return l[len(l)//2]
        
**ABOUT MY CODE**
Time:- O(n)
Space:- O(n)
Approach:- Linked List        
