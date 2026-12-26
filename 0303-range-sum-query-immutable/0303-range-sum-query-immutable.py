class NumArray:
    def __init__(self, nums: list[int]):
        self.nums = nums
    def sumRange(self, left: int, right: int) -> int:
        n = len(self.nums)
        curSum = [0]*n
        curSum[0] = self.nums[0]
        for i in range(1,n):
            curSum[i] = curSum[i-1]+self.nums[i]
        if left == 0:
            return curSum[right]
        return curSum[right]-curSum[left-1]

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)