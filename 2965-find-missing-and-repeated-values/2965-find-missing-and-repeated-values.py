class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        c = Counter()
        s = 0
        for i in grid:
            for j in i:
                c[j] += 1
                s += j
        a = c.most_common(1)[0][0]
        b = sum([x for x in range(1, (len(grid) ** 2) + 1)])
        b = b + a - s
        return [a, b]