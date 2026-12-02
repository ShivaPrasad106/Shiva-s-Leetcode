class Solution:
    def hIndex(self, citations: List[int]) -> int:
        def check(a,m):
            c=0
            for i in range(len(a)):
                if a[i]>=m:
                    c+=1
            return c>=m
        l,r=0,max(citations)
        ans=0
        while l<=r:
            m=(l+r)//2
            if check(citations,m):
                ans=m
                l=m+1
            else:
                r=m-1
        return ans