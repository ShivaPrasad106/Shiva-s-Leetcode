class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps=0
        end=0
        far=0
        n=len(nums)
        for i in range(n-1):
            far=max(far,i+nums[i])
            if i==end:
                jumps+=1
                end=far
        return jumps