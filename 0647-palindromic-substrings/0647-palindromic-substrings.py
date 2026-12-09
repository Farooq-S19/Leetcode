class Solution:
    def countSubstrings(self, s: str) -> int:
        numP = set()
        for i in range(len(s)):
            l,r=i,i
            while r<len(s):
                strs = s[l:r+1]
                if strs == strs[::-1]:
                    numP.add((l,r))
                r+=1
        return len(numP)