class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        elemSum = 0
        digSum = 0
        for i in nums:
            elemSum += i
            while i > 0:
                digSum += i % 10
                i //= 10
        return abs(elemSum - digSum)