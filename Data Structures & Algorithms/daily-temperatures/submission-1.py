class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # for this type of order we can use a monotonic decreasing stack
        # store the temperatures in a stack under the form [temp, idx]
        stack = []
        result = [0] * len(temperatures)

        for i in range(len(temperatures)):
            # if we have something in the stack and it's temperature is lower than the current one update the result[]
            while len(stack) > 0 and stack[-1][0] < temperatures[i]: 
                prev_day = stack[-1][1]
                diff = i - prev_day # how many days untill a hotter day
                result[prev_day] = diff
                stack.pop()
            # otherwise add it to the stack for further checking
            stack.append((temperatures[i], i))
        return result

        