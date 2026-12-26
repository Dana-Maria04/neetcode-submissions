class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        max_area = 0

        while i < j:
            current_area = min(heights[i], heights[j]) * (j - i)
            max_area = max(max_area, current_area)

            if heights[i] == heights[j] and heights[i + 1] > heights[j - 1]: 
                # edge case: both heights are equal -> move the one with the following height bigger
                i += 1
            elif heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        
        return max_area