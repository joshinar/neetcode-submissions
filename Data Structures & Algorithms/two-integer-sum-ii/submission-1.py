class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # count={}
        # i=0
        # while i < len(numbers):
        #     diff = target-numbers[i]
        #     if diff in count:
        #         return [count[diff], i+1]
        #     count[numbers[i]]=i+1
        #     i+=1
        l=0
        r=len(numbers)-1
        while l<r:
            curSum = numbers[l]+numbers[r]
            if curSum > target:
                r-=1
            elif curSum<target:
                l+=1
            else:
                return [l+1,r+1]

        