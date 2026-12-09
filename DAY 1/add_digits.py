class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        
        while(num>=10):
            sum=0
            while num>0:
                lastdigit=num%10
                sum+=lastdigit
                num//=10
            num=sum
        return num

s=Solution()
print(s.addDigits(845562))