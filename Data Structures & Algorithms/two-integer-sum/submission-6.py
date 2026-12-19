class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i=0
        count={}
        while i <len(nums):
            diff = target-nums[i]
            if diff in count:
                return [count[diff], i]
            else:
                count[nums[i]]=i
            i+=1
        