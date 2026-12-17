class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        RPN = {'+': 0,
               '-': 1,
               '*': 2,
               '/': 3}
        for i in range(len(tokens)):
            if(tokens[i] not in RPN):
                stack.append(int(tokens[i]))
            elif(tokens[i] == '+'):
                x = stack.pop()
                y = stack.pop()
                stack.append(int(y+x))
            elif(tokens[i] == '-'):
                x = stack.pop()
                y = stack.pop()
                stack.append(int(y-x))
            elif(tokens[i] == '*'):
                x = stack.pop()
                y = stack.pop()
                stack.append(int(y*x))
            elif(tokens[i] == '/'):
                x = stack.pop()
                y = stack.pop()
                stack.append(int(y/x))
        return stack[0]