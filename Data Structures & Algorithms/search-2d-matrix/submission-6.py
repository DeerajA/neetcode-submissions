class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left, right = 0, len(matrix)
        while left < right:
            if matrix[int((left + right - 1) / 2)][0] > target:
                right = int((left + right - 1) / 2)
            elif matrix[int((left + right - 1) / 2)][len(matrix[int((left + right - 1) / 2)]) - 1] < target:
                left = int((left + right - 1) / 2) + 1
            else:
                return target in matrix[int((left + right - 1) / 2)]
        return False
                





