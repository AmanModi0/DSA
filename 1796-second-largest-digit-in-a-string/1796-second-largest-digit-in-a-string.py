class Solution:
    def secondHighest(self, s: str) -> int:
        arr = set()
        for i in s:
            if i in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"] and i not in arr:
                arr.add(i)
        arr = list(map(int, arr))
        if len(arr) <= 1:
            return -1
        arr.sort()
        print(arr)
        return arr[-2]