class Solution:
    def trap(self, height: List[int]) -> int:
        # we know the endpoints can't store water
        # at any index we can trap max(min(left_height, right_height) - current_heigth)
        
        ans = 0
        i = 0
        j = len(height) - 1

        left_max = 0
        right_max = 0

        while i <= j:
            # Process the side with the smaller wall, since it's the bottleneck for the water level.
            if left_max <= right_max:
                # If the current bar is below the left wall, it traps water (we already know a taller or equal wall exists on the right).
                if height[i] < left_max:
                    ans += left_max - height[i]
                # Otherwise, the current bar can't trap water and becomes the new left wall.
                else:
                    left_max = height[i]
                i += 1
            # Symmetrically, the right wall is smaller, so it dictates the water level at index j.
            else:
                # If the current bar is below the right wall, it traps water above it.
                if height[j] < right_max:
                    ans += right_max - height[j]
                # Otherwise, the current bar becomes the new right wall.
                else:
                    right_max = height[j]
                j -= 1

        return ans
            