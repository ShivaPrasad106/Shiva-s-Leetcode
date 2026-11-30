class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        d={}
        x=0
        for i in range(len(nums)):
            d[nums[i]]=d.get(nums[i],0)+1
            if d[nums[i]]<=2:
                nums[x]=nums[i]
                x+=1
        return x

