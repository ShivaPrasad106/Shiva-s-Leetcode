class Solution:
    def isHappy(self, n: int) -> bool:
        d={}
        def s(n):
            x=0
            while n!=0:
                r=n%10
                x+=(r*r)
                n=n//10
            return x
        while n!=1:
            if n in d:
                return False
            d[n]=d.get(n,0)+1
            n=s(n)
        return True