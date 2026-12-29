class Solution:
    def lower(self,nums,target):
        n = len(nums)
        l = 0
        r = n-1
        low = -1
        while l<=r:
            mid = (r+l)//2
            if nums[mid]>=target:
                r = mid-1
                low = mid
            else:
                l = mid+1
        return low
    
    def upper(self,nums,target):
        n = len(nums)
        l = 0
        r = n-1
        up = -1
        while l<=r:
            mid = (r+l)//2
            if nums[mid]>target:
                r = mid-1
                up = mid
            else:
                l = mid+1
        return up

    def searchRange(self, nums: list[int], target: int) -> list[int]:
        l = self.lower(nums, target)

        if l == -1 or nums[l] != target:
            return [-1, -1]

        r = self.upper(nums, target)

        return [l, r - 1 if r != -1 else len(nums) - 1]