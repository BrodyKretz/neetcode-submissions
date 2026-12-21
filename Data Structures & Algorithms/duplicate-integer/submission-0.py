class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # make new list
        dupNums = nums
        # remove duplicates
        # if lists arnt equal 
        dupNums = set(dupNums)
        if len(dupNums) == len(nums):
            return False
        else:
            return True