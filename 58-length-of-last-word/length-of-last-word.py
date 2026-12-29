class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.strip()
        last = s.rfind(' ')
        return len(s) - last - 1