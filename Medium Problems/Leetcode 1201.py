class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, bc, ac, abc = lcm(a, b), lcm(b, c), lcm(a, c), lcm(lcm(a, b), c)

        def count(x,a,b,c,ab,ac,bc,abc):
            return x // a + x // b + x // c - x // ab - x // ac - x // bc + x // abc
        l = 1
        r = 2e9
        result = 2e9
        while l <= r:
            mid = int(l + (r - l) // 2)
            if count(mid,a,b,c,ab,ac,bc,abc) >= n:
                result = mid
                r = mid - 1
            else:
                l = mid + 1
        return result