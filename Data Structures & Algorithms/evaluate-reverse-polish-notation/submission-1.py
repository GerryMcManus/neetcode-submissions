class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStack = []
        for t in tokens:
            try:
                numStack.append(int(t))
            except:
                temp = numStack.pop()
                if t == "+":
                    numStack[-1] += temp
                if t == "*":
                    numStack[-1] *= temp
                if t == "/":
                    numStack[-1] = int(numStack[-1] /temp)
                    print(numStack[-1])
                if t == "-":
                    numStack[-1] -= temp
        return numStack[0]
