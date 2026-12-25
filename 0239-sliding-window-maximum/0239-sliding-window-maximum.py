from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = deque()
        result = []
        l= 0
        for i in range(len(nums)):
            #removing the smaller than current elemrnt
            while dq and nums[dq[-1]]<=nums[i]:
                dq.pop()
            #then add 
            dq.append(i)
            #removing the dq front 
            #removing when front is not inside the window
            if dq[0]<=i-k:
                dq.popleft()
            #adding inside the result
            if i>=k-1:
                result.append(nums[dq[0]])
        return result

            