class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digitSum = 0
        squareSum = 0
        while n > 0:
            a = n % 10
            digitSum += a
            squareSum += a * a
            n //= 10
        return (squareSum - digitSum) >= 50
