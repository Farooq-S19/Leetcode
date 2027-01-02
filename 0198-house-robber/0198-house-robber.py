class Solution:
    def rob(self, nums: list[int]) -> int:
        n =len(nums)
        dp = [-1]*n
        dp[0]= nums[0]
        for i in range(1,n):
            pick = nums[i]
            if i-2>=0:
                pick+=dp[i-2]
            notpick = 0 +dp[i-1]
            dp[i]=max(pick,notpick)
        return dp[-1]