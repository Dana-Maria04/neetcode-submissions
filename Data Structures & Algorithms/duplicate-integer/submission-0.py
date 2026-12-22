class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # initialise a hashmap that adds a key with the number if it hasn't seen it before and if it has seen it before return false
        hashmap = set()
        for i in range(len(nums)):
            if nums[i] not in hashmap:
                hashmap.add(nums[i])
            else:
                return True
        
        return False