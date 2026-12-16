class Solution:
    def minimumSum(self, num: int) -> int:
        num = str(num)
        l = list(sorted(num))
        a = l[0] + l[2]
        b = l[1] + l[3]
        return int(a) + int(b)