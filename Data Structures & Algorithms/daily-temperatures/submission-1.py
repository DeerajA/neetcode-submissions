class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        output = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):
            if stack == [] or t <= stack[-1][1]:
                stack.append([i, t])
            else:
                while(stack != [] and stack[-1][1] < t):
                    x, y = stack.pop()
                    output[x] = i - x
                stack.append([i,t])
        return output
