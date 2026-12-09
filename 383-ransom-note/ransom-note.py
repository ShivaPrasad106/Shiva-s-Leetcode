class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        d1={}
        d2={}
        for i in ransomNote:
            d1[i]=d1.get(i,0)+1
        for i in magazine:
            d2[i]=d2.get(i,0)+1
        f=True
        for i in ransomNote:
            if i not in d2 or d2[i]<d1[i]:
                f=False
                break
        return f