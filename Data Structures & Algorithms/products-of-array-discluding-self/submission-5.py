class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n
# [1,2,3,4]
        l=1
        for i in range(n):
            # [1,1,1,1] start
            # [1,1,1,1] i=0
            # [1,1,1,1] i=1
            # [1,1,2,1] i=2
            # [1,1,2,6] i=3
            output[i]=l 
            l*=nums[i]
        r=1
        # [1,2,4,6]
        # [1,1,2,8]
        # [,12,8]
        for i in range(n-1,-1,-1):
            output[i]*=r
            r*=nums[i]
        return output
