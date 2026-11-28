class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for string in s:
            if len(stack) > 0 and (self.match(stack[-1], string)):
                stack.pop()
            else:
                stack.append(string) 
        return (len(stack) == 0)

    def match(self, s,l) -> bool:
        if (s == "("):
            if (l == ")"):
                return True
        if (s == "["):
            if (l == "]"):
                return True
        if (s == "{"):
            if (l == "}"):
                return True
        return False