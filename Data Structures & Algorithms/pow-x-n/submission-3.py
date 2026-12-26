class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1
        neg = False
        
        if n < 0:
            neg = True
            n = -n
        while n > 0:
            if n & 1:
                res *= x
            x *= x
            n >>= 1
        if neg:
            res = 1/res
        if x < 0 and n % 2 == 1:
            res = -res
        return res