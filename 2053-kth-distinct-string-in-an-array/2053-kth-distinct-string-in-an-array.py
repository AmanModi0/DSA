class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c = Counter(arr)
        dist = 1
        for i in c:
            if c[i] == 1:
                if dist == k:
                    return i
                dist += 1
        return ""