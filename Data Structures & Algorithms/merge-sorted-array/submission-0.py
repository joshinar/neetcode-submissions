class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = -(len(nums2))
        for n in nums2:
            nums1[i]=n
            i+=1
        return nums1.sort()
        # l=0
        # r=len(nums1)-1
        # [10,20,20,40,1,2]


        