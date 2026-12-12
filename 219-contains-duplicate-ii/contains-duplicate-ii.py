class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        n=len(nums)
        d={}
        flag=False
        for i in range(n):
            if nums[i] in d:
                if abs(d[nums[i]]-i)<=k:
                    flag=True
                    break
            d[nums[i]]=i
        return flag