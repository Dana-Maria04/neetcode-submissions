class Solution:
    def findMin(self, nums: List[int]) -> int:
        # fancy binary search:
        # our min will be the leftmost element (basically nums[left])
        # we compare nums[mid] with nums[left] and if it is bigger then we update the bounderies 
        # to get the smallest nums[left]
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (right + left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]