class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        letter_count = {}
        for char in s:
            letter_count[char] = letter_count.get(char, 0) + 1
        for char in t:
            if char not in letter_count.keys() or not letter_count[char]:
                return False
            letter_count[char] -= 1
        return True

