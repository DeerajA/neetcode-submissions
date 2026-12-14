class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        most_water = 0
        while (l < r):
            water = (r-l) * min(heights[l],(heights[r]))
            if(water > most_water):
                most_water = water
            if(heights[l] < heights[r]):
                l += 1
            else:
                r -= 1
        return most_water