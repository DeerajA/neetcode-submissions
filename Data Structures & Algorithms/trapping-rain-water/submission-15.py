class Solution:
    def trap(self, height: List[int]) -> int:
        
        max_left, l = [0] * len(height), height[0]
        for i in range(0, len(height) - 1):
            if l < height[i]:
                l = height[i]
            max_left[i] = l
        
        max_right, r = [0] * len(height), height[len(height) - 1]
        for i in range(len(height) - 1, 0, -1):
            if r < height[i]:
                r = height[i]
            max_right[i] = r

        water = 0
        for i in range(1, len(height) -1):
            water += max(0, min(max_left[i-1], max_right[i+1]) - height[i])
        return water