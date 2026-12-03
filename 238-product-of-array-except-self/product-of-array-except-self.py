class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        pp=[1]*n
        sp=[1]*n
        pp[0]=nums[0]
        sp[n-1]=nums[n-1]
        for i in range(1,n):
            pp[i]=pp[i-1]*nums[i]
        for i in range(n-2,-1,-1):
            sp[i]=sp[i+1]*nums[i]
        b=[1]*n
        for i in range(n):
            if i==0:
                b[i]=sp[i+1]
            elif i==n-1:
                b[i]=pp[i-1]
            else:
                b[i]=sp[i+1]*pp[i-1]
        return b