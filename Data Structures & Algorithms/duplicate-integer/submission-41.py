class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numbers = {}
        hasDuplicate = False

        if nums:
            numbers[f"{nums[0]}"] = 0
            for num in nums:
                if not (f"{num}" in numbers):
                    numbers[f"{num}"] = 0
                numbers[f"{num}"] += 1
                if (numbers[f"{num}"] == 2):
                    hasDuplicate = True
            
        return hasDuplicate
