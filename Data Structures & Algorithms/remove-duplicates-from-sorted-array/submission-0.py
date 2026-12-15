class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        c=0
        count={}
        for num in nums:
            if num in count:
                count[num]+=1
            else:
                count[num]=1
        for k, v in count.items():
            nums[c]=k
            c+=1
        return c
            
            


        