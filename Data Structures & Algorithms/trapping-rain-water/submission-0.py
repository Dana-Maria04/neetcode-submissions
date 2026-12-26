class Solution:
    def trap(self, height: List[int]) -> int:
        # we know the endpoints can't store water
        # at any index we can trap max(min(left_height, right_height) - current_heigth)
        
        ans = 0
        i = 0
        j = len(height) - 1

        leftmax = 0
        rightmax = 0

        while i <= j:
            if leftmax <= rightmax:
                if height[i] < leftmax:
                    ans += leftmax - height[i]
                else:
                    leftmax = height[i]

                i += 1
            else:
                if height[j] < rightmax:
                    ans += rightmax - height[j]
                else:
                    rightmax = height[j]
                    
                j -= 1
        return ans
            