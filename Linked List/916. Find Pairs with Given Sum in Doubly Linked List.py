**QUESTION**
916. Find Pairs with Given Sum in Doubly Linked List
Given the head of a sorted doubly linked list of positive distinct integers, and a target integer, return a 2D array containing all unique pairs of nodes (a, b) such that a + b == target.
Each pair should be returned as a 2-element array [a, b] with a < b. The list is sorted in ascending order. If there are no such pairs, return an empty list.

**CONSTRAINTS**
0 <= number of nodes <= 105
1 <= Node.val <= 105
1 <= target <= 105
The linked list is sorted in strictly increasing order
The linked list contains distinct values

**CODE**
'''
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None
'''

class Solution:
    def findPairsWithGivenSum(self, head, target):
        # Your code goes here
        l=[]
        if not head:
            return l
        i=head
        j=head
        while j.next!=None:
            j=j.next
        while i.val<j.val:
            if i.val+j.val==target:
                l.append([i.val,j.val])
                if i.next:
                    i=i.next
                if j.prev:
                    j=j.prev
            elif i.val+j.val>target:
                if j.prev:
                    j=j.prev
            else:
                if i.next:
                    i=i.next
        return l

**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Linked List
