class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        count=0
        original=num
        while(num>0):
            lastDigit=num%10
            if(original%lastDigit==0):
                count+=1
            num//=10
        return count

s=Solution()
print(s.countDigits(1248))