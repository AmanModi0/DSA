class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        s = 0
        for i in nums:
            if len(str(i)) == 1:
                s += i
            else:
                s += int(max(list(str(i))) * len(str(i)))
        return s