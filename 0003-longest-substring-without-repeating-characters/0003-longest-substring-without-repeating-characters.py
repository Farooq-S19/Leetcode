class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        output = -1
        count = {}
        l = 0
        if s == "":
            return 0
        for i in range(len(s)):
            count[s[i]] = count.get(s[i],0)+1
            while count[s[i]]>1:
                count[s[l]]-=1
                l+=1
            curLen = i-l+1
            output = max(curLen,output)
        return output