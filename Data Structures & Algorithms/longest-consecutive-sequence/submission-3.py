class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        count=set(nums)
        res=0
        for num in nums:
            if (num-1) not in count:
                cur=1
                while (num+cur) in count:
                    cur+=1
                res=max(res, cur)
        return res
                
