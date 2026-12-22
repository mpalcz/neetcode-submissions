class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums or len(nums) == 1:
            return False
        nums_set = set()
        for i in range(len(nums)):
            if nums[i] in nums_set:
                return True
            nums_set.add(nums[i])
        return False