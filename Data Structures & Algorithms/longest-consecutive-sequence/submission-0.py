class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # brute force : sort and count the length -> O(nlogn)
        
        # the problem is where do i know if the number is the start of a seq
        # if we substarct 1 from it and the result can be found in the set of numbers
        # then it is not the start of the seq

        num_set = set(nums)
        length = 0
        longest = 0

        for num in num_set:
            # we found the start of a sequence
            if (num - 1) not in num_set:
                length = 1
            # count until we can't find the end no more
                while (num + length) in num_set:
                    length += 1
                longest = max(longest, length)
        return longest 

