class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []  # indexes only
        for i, t in enumerate(temperatures):
            while stack and t > temperatures[stack[-1]]:
                indice = stack.pop()
                res[indice] = i - indice
            stack.append(i)   # just the position, no temp
        return res