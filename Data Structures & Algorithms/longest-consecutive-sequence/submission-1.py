class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        consecutive = [0]
        for num in nums:
            if num-1 in nums:
                pass
            else:
                temp = num
                seq=[temp]
                while temp+1 in nums:
                    seq.append(temp+1)
                    temp += 1
                consecutive.append(len(seq))
        return max(consecutive)





