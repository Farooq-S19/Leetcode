class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0]*n
        sufix = [0]*n

        for i in range(1,n):
            prefix[i] = prefix[i-1]+nums[i-1]
        
        for j in range(n-2,-1,-1):
            sufix[j] = sufix[j+1]+nums[j+1]
        
        for k in range(n):
            if prefix[k]==sufix[k]:
                return k
        return -1