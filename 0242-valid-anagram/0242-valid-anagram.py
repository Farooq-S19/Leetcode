class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s)!=len(t):
            return False
        freq={}
        for char in s:
            freq[char] = freq.get(char,0)+1
        for char in t:
            if char not in freq:
                return False
            freq[char] = freq.get(char,0)-1
        return all(values==0 for values in freq.values())