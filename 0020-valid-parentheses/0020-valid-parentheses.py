class Solution:
    def isValid(self, s: str) -> bool:
        stac :list[str]=[]
        for p in s:
            if p =='(' or p=='{' or p=='[':
                stac.append(p)
                continue
            if len(stac)==0:
                return False
            last = stac[-1]
            if p==")" and last!="(":
                return False
            if p=="}" and last!="{":
                return False
            if p=="]" and last!="[":
                return False
            stac.pop()
        return len(stac)==0
