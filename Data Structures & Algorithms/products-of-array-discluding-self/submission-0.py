class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output_array = [1] * len(nums)

        product = 1
        for index_num in range(len(nums) - 1):
            num = nums[index_num]
            product *= num
            output_array[index_num + 1] = product

        product = 1
        for index_num in range(len(nums) - 2, -1, -1):
            num = nums[index_num]
            product *= nums[index_num + 1]
            output_array[index_num] *= product
        return output_array
