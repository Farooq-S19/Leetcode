class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = defaultdict(list)
        for s in strs:
            count = [0]*26
            for c in s :
                count[ord(c)-ord("a")]+=1
            group[tuple(count)].append(s)
        return list(group.values())