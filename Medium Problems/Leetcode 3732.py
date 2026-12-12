class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        x = max(abs(nums[-1]), abs(nums[0]))
        y = 1
        if x == nums[-1]:
            y = max(abs(nums[-2]), abs(nums[0]))
        else:
            y = max(abs(nums[-1]), abs(nums[1]))
        return x * y * (10 ** 5)