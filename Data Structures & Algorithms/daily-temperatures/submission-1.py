class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # result = []

        # for i in range(len(temperatures)):
        #     wait = 0
        #     for j in range(i + 1, len(temperatures)):
        #         if temperatures[i] < temperatures[j]:
        #             wait = j - i
        #             break
        #     result.append(wait)

        # return result

        result = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_index = stack.pop()
                result[prev_index] = i - prev_index

            stack.append(i)
        return result        