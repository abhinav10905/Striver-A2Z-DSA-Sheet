**QUESTION**
142. Linked List Cycle II
Given the head of a linked list, return the node where the cycle begins. If there is no cycle, return null.
There is a cycle in a linked list if there is some node in the list that can be reached again by continuously following the next pointer. Internally, pos is used to denote the index of the node that tail's next pointer is connected to (0-indexed). It is -1 if there is no cycle. Note that pos is not passed as a parameter.
Do not modify the linked list.

**CONSTRAINTS**
The number of the nodes in the list is in the range [0, 104].
-105 <= Node.val <= 105
pos is -1 or a valid index in the linked-list.
Follow up: Can you solve it using O(1) (i.e. constant) memory?

**CODE**
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        a=head
        b=head
        while a and  a.next:
            a=a.next.next
            b=b.next
            if a==b:
                b=head
                while a!=b:
                    a=a.next
                    b=b.next
                return b
        return None
        
**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
