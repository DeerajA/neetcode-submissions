class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left, right = 0, len(matrix)
        while left < right:
            mid = int((left + right - 1) / 2)
            if matrix[mid][0] > target:
                right = mid
            elif matrix[mid][len(matrix[mid]) - 1] < target:
                left = mid + 1
            else:

                return target in matrix[mid]
        return False
                





