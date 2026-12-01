**QUESTION**
55. Jump Game
You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position.
Return true if you can reach the last index, or false otherwise.

**CONSTRAINTS**
1 <= nums.length <= 104
0 <= nums[i] <= 105

**CODE**
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        c=nums[0]
        n=len(nums)-1
        i=0
        while c>0:
            if n==0:
                return True
            c-=1
            n-=1
            i+=1
            c=max(c,nums[i])
        if n==0:
            return True
        return False
            
**ABOUT MY CODE**
Time:- O(n)
Space:- O(1)
Approach:- Greedy
