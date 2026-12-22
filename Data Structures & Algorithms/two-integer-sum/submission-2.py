class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) == 2:
            return [0, 1]
        seen = {}
        for i in range(len(nums)):
            seek = target - nums[i]
            if seek in seen:
                return[seen[seek], i]
            if nums[i] not in seen:
                seen[nums[i]] = i
            

