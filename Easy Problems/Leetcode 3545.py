from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        d = len(count.keys())
        if d <= k:
            return 0
        ls = sorted(count.values())
        i = 0
        res = 0
        while d > k:
            d -= 1
            res += ls[i]
            i += 1
        return res 