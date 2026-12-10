class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        n=len(nums)
        for i in range(n):
            d[nums[i]]=i
        m=len(operations)
        for i in range(m):
            new=operations[i][1]
            idx=d[operations[i][0]]
            d[new]=idx
            del d[operations[i][0]]
        l=[0]*n
        for i in d:
            id=d[i]
            l[id]=i
        return l