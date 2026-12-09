class Solution:
    def bestTime(self,prices):
        minprice=prices[0]
        maxprofit=0
        for i in range(1,len(prices)):
            currprice=prices[i]
            profit=currprice-minprice
            maxprofit=max(maxprofit,profit)
            minprice=min(minprice,currprice)
        return maxprofit
    
s=Solution()
print(s.bestTime([7,1,3,6]))