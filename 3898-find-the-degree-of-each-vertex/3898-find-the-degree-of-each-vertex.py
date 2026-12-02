class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        ans = []
        for i in range(len(matrix[0])):
            count = 0
            for j in matrix:
                count += j[i]
            ans.append(count)
        return ans