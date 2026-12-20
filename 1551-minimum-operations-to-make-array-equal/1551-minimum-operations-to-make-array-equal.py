class Solution:
    def minOperations(self, n: int) -> int:
        arr = [(2 * i) + 1 for i in range(n)]
        ops = 0
        for i in arr:
            ops += abs(n - i)
        return ops // 2