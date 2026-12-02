class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        storage=0
        l =0
        r=len(height)-1
        while l<r:
            stored = min(height[l],height[r])*(r-l)
            storage = max(storage,stored)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return storage