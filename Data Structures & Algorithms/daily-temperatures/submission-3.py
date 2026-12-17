class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            while(stack != [] and stack[-1][1] < t):
                x, _ = stack.pop()
                output[x] = i - x
            stack.append([i,t])

        return output
