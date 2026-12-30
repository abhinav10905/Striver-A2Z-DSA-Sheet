**QUESTION**
19. Remove Nth Node From End of List
Given the head of a linked list, remove the nth node from the end of the list and return its head.

**CONSTRAINTS**
The number of nodes in the list is sz.
1 <= sz <= 30
0 <= Node.val <= 100
1 <= n <= sz

**CODE**
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        c=0
        cur=head
        while cur:
            cur.next=cur.next
            cur=cur.next
            c+=1
        d=c-n-1
        c=0
        cur=head
        if d==-1:
            return head.next
        while True:
            if c==d:
                cur.next=cur.next.next
                cur=cur.next
                break
            else:
                cur.next=cur.next
                cur=cur.next
                c+=1
        return head
        
**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
