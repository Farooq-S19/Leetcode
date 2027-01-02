class Solution:
    def fib(self, n: int) -> int:
        if n<2:
            return n
        prev_2 = 0
        prev_1 = 1
        for i in range(3, n+1):
            prev_2,prev_1 = prev_1,prev_1+prev_2
            # prev_1 = prev_1+prev_2
        return prev_1+prev_2