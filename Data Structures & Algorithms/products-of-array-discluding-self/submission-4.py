class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n

        # Pass 1: output[i] = product of all elements to the LEFT of i
        left = 1
        for i in range(n):
            output[i] = left
            left *= nums[i]

        # Pass 2: multiply by product of all elements to the RIGHT of i
        right = 1
        for i in range(n - 1, -1, -1):
            output[i] *= right
            right *= nums[i]

        return output