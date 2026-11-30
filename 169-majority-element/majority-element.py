class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        x=float('-inf')
        ans=-1
        for i in d:
            if d[i]>x:
                ans=i
                x=d[i]
        return ans