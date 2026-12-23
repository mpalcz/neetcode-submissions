class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        visited = set()
        longest = 0
        for num in nums:
            if num in visited:
                continue
            current_length = 1
            right = num + 1
            left = num - 1
            while right in nums_set and right not in visited:
                current_length += 1
                visited.add(right)
                right += 1
            while left in nums_set and left not in visited:
                current_length += 1
                visited.add(left)
                left -= 1
            longest = max(longest, current_length)
        return longest

        