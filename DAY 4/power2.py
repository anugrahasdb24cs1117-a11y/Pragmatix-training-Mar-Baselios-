
class Solution(object):
    def isPowerOfTwo(self, n):
        if n <= 0:
            return False
        x = 1
        while x < n:
            x = x * 2
        if x == n:
            return True
        else:
            return False

s=Solution
print(s.isPowerOfTwo(8))