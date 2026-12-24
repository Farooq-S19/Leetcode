class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result = {}
        stack = []
        for i in range(len(nums2)-1,-1,-1):
            while stack and stack[-1]<nums2[i]:
                stack.pop()
            if stack:
                result[nums2[i]] = stack[-1]
            else:
                result[nums2[i]] = -1
            stack.append(nums2[i])
        ans = [0]* len(nums1)
        for j in range(len(nums1)):
            ans[j] = result[nums1[j]]
        return ans