class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i in range(len(nums)):
            if( (target - nums[i]) not in map):
                map[nums[i]] = i
            else:
                return [map[target - nums[i]], i]


# 3 4 5 6 ,target = 7
# map ={}
# i  = 0 => 7 - 3 = 4 not in map => map{3: 1}
# map= {3: 1}
# i  = 1 => 7 - 4 = 3 in map => [1, 0]
