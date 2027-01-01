class Solution:
    def search(self, nums: List[int], target: int) -> int:
        index = 0
        while len(nums) > 0:
            avg = int(len(nums) / 2)
            if nums[avg] == target:
                return avg + index
            elif nums[avg] < target:
                nums = nums[avg+1:]
                index += avg+1
            else:
                nums = nums[:avg]
        return -1