class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        d=Counter(nums)
        r=0
        for i in d:
            if i-1 not in d:
                c=1
                while i+c in d:
                    c+=1
                r=max(r,c)
        return r