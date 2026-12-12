class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #k=0 and keep incrementing if that doesn't match to val
        # go through all elements to check the val exists
        k=0
        for n in nums:
            if n !=val:
                nums[k]=n
                k+=1
        return k
            


        