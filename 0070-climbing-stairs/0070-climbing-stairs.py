class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        #tabluation :
        step1 = 1
        step2 = 2
        if n<=2:
            return n
        for i in range(4,n+1):
            step1,step2 = step2,step1+step2
        return step1+step2