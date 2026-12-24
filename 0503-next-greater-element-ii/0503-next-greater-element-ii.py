class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        new = nums+nums
        stack = []
        n = len(nums)
        ans = [-1]*n
        for i in range(len(new)-1,-1,-1):
            while stack and stack[-1]<=new[i]:
                stack.pop()
            index = i%n
            if stack :
                ans[index] = stack[-1]
            else:
                ans[index] = -1
            stack.append(new[i])
        return ans