class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        p1,p2=0,0
        m,n=len(s),len(t)
        while p2<n and p1<m:
            if t[p2]==s[p1]:
                p1+=1
                p2+=1
            else:
                p2+=1
        return True if p1==m else False
        
        