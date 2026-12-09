class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        d1={}
        d2={}
        x=s.split()
        if len(pattern)!=len(x):
            return False
        for i in range(len(pattern)):
            if (pattern[i] in d1 and x[i]!=d1[pattern[i]]) or (x[i] in d2 and pattern[i]!=d2[x[i]]):
                return False
            d1[pattern[i]]=x[i]
            d2[x[i]]=pattern[i]
        return True