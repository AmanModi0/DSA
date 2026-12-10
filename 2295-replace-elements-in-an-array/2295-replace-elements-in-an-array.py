class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        d = {}
        for i in range(len(nums)):
            d[nums[i]] = i
        for a, b in operations:
            i = d[a]
            nums[i] = b
            d[b] = i
            del d[a]
        return nums