class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        l = r = 0
        seen = set()
        length = 0
        while r < len(s):
            while s[r] in seen:
                seen.discard(s[l])
                l += 1
            seen.add(s[r])
            length = max(length, r - l + 1)
            r += 1
        return length



