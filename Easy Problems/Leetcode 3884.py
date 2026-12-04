class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s) - 1
        if not n:
            return 0
        for i in range(n):
            if s[i] == s[n - i]:
                return i
        return -1