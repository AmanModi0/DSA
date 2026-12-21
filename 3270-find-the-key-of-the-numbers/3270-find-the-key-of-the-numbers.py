class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        l = list(map(str, [num1, num2, num3]))
        for i in range(len(l)):
            while len(l[i]) < 4:
                l[i] = "0" + l[i]
        key = ""
        for i in range(4):
            m = float(inf)
            for j in l:
                m = min(m, int(j[i]))
            key += str(m)
        return int(key)