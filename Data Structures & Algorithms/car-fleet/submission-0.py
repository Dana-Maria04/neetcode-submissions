class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # compute the time = (target - position) / speed , store them in the stack and if the time
        # is smaller then it will start a fleet
        # O(n) extra space is standard and unavoidable here to pair and sort the
        # parallel position and speed arrays while preserving their correspondence.

        pair = []
        for i in range(len(position)):
            pair.append((position[i], speed[i]))
        
        pair.sort(reverse=True)

        stack = []
        for pos, sp in pair:
            time = (target - pos) / sp
            # use a similar approach as in the daily temperatures problem
            if len(stack) == 0 or stack[-1] < time:
                stack.append(time)

        return len(stack)
