class Solution:
    def canJump(self, nums: list[int]) -> bool:
        x=0
        n=len(nums)
        f=True
        for i in range(0,n):
            if i>x:
                return False
            x=max(x,i+nums[i])
        return f