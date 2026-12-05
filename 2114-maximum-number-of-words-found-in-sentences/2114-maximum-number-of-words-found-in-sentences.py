class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        m = 0
        for i in sentences:
            m = max(m, len(i.split()))
        return m