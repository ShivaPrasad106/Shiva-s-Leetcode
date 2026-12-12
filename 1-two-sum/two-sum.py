class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        l=[0]*2
        for i in range(len(nums)):
            if target-nums[i] in d:
                l[0],l[1]=d[target-nums[i]],i
            else:
                d[nums[i]]=i
        return l
            