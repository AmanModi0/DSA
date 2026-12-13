class Solution:
    def replaceDigits(self, s: str) -> str:
        a = list(s)
        print(a)
        for i in range(len(a)):
            if a[i] in ["0","1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                a[i] = chr(ord(a[i - 1]) + int(a[i]))
        return "".join(a)
