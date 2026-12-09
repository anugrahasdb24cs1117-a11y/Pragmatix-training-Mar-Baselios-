class solution:
    def ispalindrome(self,x):
        if x<0:
            return False
        temp=x
        reverse=0
        
        while x>0:
            lastdigit=x%10
            reverse=reverse*10+lastdigit
            x=x//10
            
        if(temp==reverse):
            return True
        
