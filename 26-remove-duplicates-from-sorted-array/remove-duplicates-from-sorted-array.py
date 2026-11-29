class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        p1,p2=0,0
        c=0
        x=0
        for p2 in range(len(nums)):
            if nums[p1]!=nums[p2]:
                x+=1
                nums[x]=nums[p2]
                p1=p2
        return x+1