class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res = ""
        for i in words:
            res += i
            if s == res:
                return True
        return False