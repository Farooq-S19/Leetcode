class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        nums = [0]*n
        val =0
        for i in range(n):
            nums[i] = start+2*(i)
            val = val^nums[i]
        # for num in nums:
        return val 
