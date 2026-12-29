class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        stack = []
        intervals.sort()
        for interval in intervals:
            if stack and stack[-1]>= interval[0] and stack[-1]<interval[1]:
                stack.pop()
                stack.append(interval[1])
                continue
            elif stack and stack[-1]>=interval[0] and stack[-1]>=interval[1]:
                continue
            stack.append(interval[0])
            stack.append(interval[1])
        
        nums =list(stack)
        n = len(nums)
        pair = []
        if nums and n%2==0:
            l =0
            r =1
            while r<n:
                pair.append([nums[l],nums[r]])
                l = r+1
                r = l+1
        return pair