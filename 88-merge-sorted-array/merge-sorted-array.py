class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        x=(m+n)-1
        p1=m-1
        p2=n-1
        while p1>=0 and p2>=0:
            if nums2[p2]>=nums1[p1]:
                nums1[x]=nums2[p2]
                p2-=1
            elif nums1[p1]>nums2[p2]:
                nums1[x]=nums1[p1]
                p1-=1
            x-=1
        while p2>=0:
            nums1[x]=nums2[p2]
            p2-=1
            x-=1
        return nums1

        """
        Do not return anything, modify nums1 in-place instead.
        """
        