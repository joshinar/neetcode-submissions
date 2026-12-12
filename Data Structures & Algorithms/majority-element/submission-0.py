class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        target = len(nums)/2
        cur={}
        for n in nums:
            if n in cur:
                cur[n]+=1
            else:
                cur[n]=1
        for k,v in cur.items():
            if cur[k]>target:
                return k
        