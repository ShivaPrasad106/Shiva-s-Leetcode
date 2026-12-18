class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        l=[]
        nums.sort()
        n=len(nums)
        for i in range(n):
            p1=i+1
            p2=n-1
            if i>0 and nums[i]==nums[i-1]:continue
            while p1<p2:
                s=nums[i]+nums[p1]+nums[p2]
                if s==0:
                    l.append([nums[i],nums[p1],nums[p2]])
                    p1+=1
                    p2-=1
                    while p1<p2 and nums[p1]==nums[p1-1]:
                        p1+=1
                    while p1<p2 and nums[p2]==nums[p2+1]:p2-=1
                elif s>0:
                    p2-=1
                else:
                    p1+=1
        return l