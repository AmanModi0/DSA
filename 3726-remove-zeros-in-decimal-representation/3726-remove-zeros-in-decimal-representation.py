class Solution:
    def removeZeros(self, n: int) -> int:
        l = [i for i in str(n) if i != "0"]
        return int("".join(l))