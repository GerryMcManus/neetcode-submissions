class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStack = []
        for t in tokens:
            if t == "+":
                temp = numStack.pop()
                numStack[-1] += temp
            elif t == "*":
                temp = numStack.pop()
                numStack[-1] *= temp
            elif t == "/":
                temp = numStack.pop()
                numStack[-1] = int(numStack[-1] /temp)
            elif t == "-":
                temp = numStack.pop()
                numStack[-1] -= temp
            else:
                numStack.append(int(t))
        return numStack[0]
