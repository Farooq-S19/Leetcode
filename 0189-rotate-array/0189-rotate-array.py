class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        self.reverce(0,len(nums)-1,nums)
        k=k%len(nums)
        self.reverce(0,k-1,nums)
        self.reverce(k,len(nums)-1,nums)
    def reverce(self,l,r,nums):
        while l<r:
            nums[l],nums[r] = nums[r],nums[l]
            l+=1
            r-=1
        