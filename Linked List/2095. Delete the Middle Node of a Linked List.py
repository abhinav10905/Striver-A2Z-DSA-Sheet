**QUESTION**
2095. Delete the Middle Node of a Linked List
You are given the head of a linked list. Delete the middle node, and return the head of the modified linked list.
The middle node of a linked list of size n is the ⌊n / 2⌋th node from the start using 0-based indexing, where ⌊x⌋ denotes the largest integer less than or equal to x.
For n = 1, 2, 3, 4, and 5, the middle nodes are 0, 1, 1, 2, and 2, respectively.

**CONSTRAINTS**
The number of nodes in the list is in the range [1, 105].
1 <= Node.val <= 105

**CODE**
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        c=0
        cur=head
        while cur:
            cur.next=cur.next
            cur=cur.next
            c+=1
        if c%2==0:
            d=c//2-1
        else:
            d=c//2-1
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
