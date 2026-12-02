class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [0,1]
        i2 = i3 = i5 = 1
        for i in range(2,n + 1):
            temp1 = ugly[i2] * 2
            temp2 = ugly[i3] * 3
            temp3 = ugly[i5] * 5
            mn = min(temp1,temp2,temp3)
            ugly.append(mn)
            if mn == ugly[i2] * 2:
                i2 += 1
            if mn == ugly[i3] * 3:
                i3 += 1
            if mn == ugly[i5] * 5:
                i5 += 1
        return ugly[n]