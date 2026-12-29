class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l = 1
        r = max(piles)
        speed = float('inf')
        while l<=r:
            mid = (l+r)//2
            total = 0
            for num in piles:
                total+=(num-1)//mid+1
            if total> h:
                 l = mid+1
            else:
                speed = min(mid,speed)
                r = mid-1
        return speed

