class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums)==1:
            return nums
        mid=len(nums)//2
        left=self.sortArray(nums[0:mid])
        right=self.sortArray(nums[mid:])

        return self.merge(left,right)

    def merge(self, left, right):
        l=0
        r=0
        output=[]
        while l < len(left) and r < len(right):
            if left[l]<=right[r]:
                output.append(left[l])
                l+=1
            else:
                output.append(right[r])
                r+=1
        output.extend(left[l:])
        output.extend(right[r:])
        return output               



        