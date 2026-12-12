class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = list(map(lambda x: abs(x), nums))
        nums.sort()
        return (10**5) * nums[-1] * nums[-2]