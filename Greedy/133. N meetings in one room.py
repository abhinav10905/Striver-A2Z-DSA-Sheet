**QUESTION**
133. N meetings in one room
Given one meeting room and N meetings represented by two arrays, start and end, where start[i] represents the start time of the ith meeting and end[i] represents the end time of the ith meeting, determine the maximum number of meetings that can be accommodated in the meeting room if only one meeting can be held at a time. A meeting starting at the same time another meeting ends is considered overlapping.

**CONSTRAINTS**
1 <= N <= 105
0 <= start[i] < end[i] <= 105

**CODE**
class Solution:
    def maxMeetings(self, start, end):
        #your code goes here
        l=[]
        for i in range (0,len(end)):
            a=[start[i],end[i]]
            l.append(a)
        l.sort()
        c=0
        nd=0
        for i in l:
            if i[0]>nd:
                c+=1
                nd=i[1]
            if i[1]<nd:
                nd=i[1]
        return c

**ABOUT MY CODE**
Time:- O(nlog(n))
Space:- O(n)
Approach:- Greedy
