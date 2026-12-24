class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i, temperature in enumerate(temperatures):
           while stack and temperature > temperatures[stack[-1]]:
              ans = stack.pop()
              res[ans] = i - ans
           stack.append(i)
        return res
        