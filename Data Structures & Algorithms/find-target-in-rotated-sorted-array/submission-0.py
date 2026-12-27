class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            # 1. Check if the LEFT half is sorted
            if nums[left] <= nums[mid]:
                # Is target within [nums[left], nums[mid])?
                if nums[left] <= target < nums[mid]:
                    right = mid - 1   # yes -> search in the left half
                else:
                    left = mid + 1    # no -> search in the right half

            # 2. Otherwise, the RIGHT half is guaranteed to be sorted
            else:
                # Is target within (nums[mid], nums[right]]?
                if nums[mid] < target <= nums[right]:
                    left = mid + 1    # yes -> search in the right half
                else:
                    right = mid - 1   # no -> search in the left half

        return -1
