class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c = Counter(s)
        dels = 0
        l = [c[i] for i in c]
        l.sort()
        a = len(l)
        if a - k > 0:
            for i in range(a - k):
                dels += l[i]
        return dels