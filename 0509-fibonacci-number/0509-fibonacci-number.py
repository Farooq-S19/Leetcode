class Solution:
    def fib(self, n: int) -> int:
        dp = [0] * (n + 1)

        def Fibo(k):
            if k < 2:
                return k
            if dp[k] != 0:
                return dp[k]

            dp[k] = Fibo(k - 1) + Fibo(k - 2)
            return dp[k]

        return Fibo(n)