class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        m = len(s)
        n = len(t)

        if t=="" or m<n:
            return "" 

        window = {}
        tdict = {}
        have = 0
        for ch in t :
            tdict[ch] = tdict.get(ch,0)+1
        need = len(tdict)
        
        l = 0
        res = [-1,-1]
        resLen = float('inf')

        for r in range(m):
            ch = s[r]
            window[ch] = window.get(ch,0)+1
            if ch in tdict and tdict[ch] == window[ch]:
                have+=1
            #now moving left 
            while need == have:
                #result changeing
                if (r-l+1)<resLen:
                    res = [l,r]
                    resLen = r-l+1
                #change the window dictionary
                window[s[l]] -=1
                #check if the remove char will effect 
                if s[l] in tdict and window[s[l]]<tdict[s[l]]:
                    have-=1
                #increment left
                l+=1 
        start,end = res
        return s[start:end+1] if resLen != float('inf') else  ""