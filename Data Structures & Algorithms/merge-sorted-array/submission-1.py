class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # i = -(len(nums2))
        # for n in nums2:
        #     nums1[i]=n
        #     i+=1
        # return nums1.sort()
        # l=0
        # r=len(nums1)-1
        # [10,20,20,40,0,40] [1,2]
        last = m+n-1
        i=m-1
        j=n-1
        while j>=0:
            if i>= 0 and nums1[i] > nums2[j]:
                nums1[last]=nums1[i]
                i-=1
            else:
                nums1[last]=nums2[j]
                j-=1
            last-=1



        