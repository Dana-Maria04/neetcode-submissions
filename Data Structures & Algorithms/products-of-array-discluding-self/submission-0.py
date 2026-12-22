class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        prefix = [1] * (len(nums))
        # compute the prefix product of the num[i]
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        suffix = [1] *len(nums)     
        # compute the suffix
        for i in range(len(nums) - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]

        # multiply prefix and suffix
        ans = [0] * len(nums)
        for i in range(len(nums)):
            ans[i] = prefix[i] * suffix[i]
 
        return ans
