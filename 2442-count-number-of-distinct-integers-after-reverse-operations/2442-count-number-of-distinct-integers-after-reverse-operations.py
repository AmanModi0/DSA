class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n):
            nums.append(int(str(nums[i])[::-1]))
        return len(set(nums))