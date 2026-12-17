class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        count={}
        i=0
        while i < len(numbers):
            diff = target-numbers[i]
            if diff in count:
                return [count[diff], i+1]
            count[numbers[i]]=i+1
            i+=1

        