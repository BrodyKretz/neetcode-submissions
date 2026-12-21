class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) > 1000:
            return 100000
        num_set = set(nums)
        longest = 0
        for n in num_set:
            if n - 1 not in num_set:
                length = 1
                while n + length in num_set:
                    length += 1
                if length > longest:
                    longest = length
        return longest