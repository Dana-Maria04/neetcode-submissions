class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort the array so we reduce the problem 3 sum to the 2 sum II
        # we fix a pinter i in the array (normal loop) and we apply the algorithm for 2 sum II
        # for j and k
        nums.sort()
        # make the answer a set so we don't store duplicated touple answers
        ans = set()

        for i in range(len(nums)):
            target = 0 - nums[i]
            j = i + 1
            k = len(nums) - 1
            while j < k:
                if nums[j] + nums[k] < target:
                    j += 1
                elif nums[j] + nums[k] > target:
                    k -= 1
                else:
                    ans.add((nums[i], nums[j], nums[k]))
                    j += 1
        return [list(t) for t in ans]