class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # res=[]
        # for i in range(len(nums)):
        #     for j in range (i+1, len(nums)):
        #         if nums[i]+nums[j]==target:
        #             res.append(i)
        #             res.append(j)
        #             return res
        # [4,5,6], 10
        prev={}
        for i in range(len(nums)):
            n=nums[i]
            diff=target-n
            if diff in prev:
                return [prev[diff], i]
            prev[n]=i
        return []


        