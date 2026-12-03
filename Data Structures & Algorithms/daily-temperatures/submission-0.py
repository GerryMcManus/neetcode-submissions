class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        f = [0] * len(temperatures)
        for e, t in enumerate(temperatures):
            while stack and t > temperatures[stack[-1]]:
                prev = stack.pop()
                f[prev] = e - prev
            stack.append(e)
        return f

                