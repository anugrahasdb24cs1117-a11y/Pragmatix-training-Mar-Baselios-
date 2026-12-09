class Solution:
    def longestsubstring(self,s):
        maxlength=0
        left=0
        hashSet=set()
    
        for right in range (len(s)):
            while s[right] in hashSet:
                hashSet.remove(s[left])
                left+=1
            hashSet.add(s[right])
            maxlength=max(maxlength,right-left+1)
        return maxlength
    
s=Solution()
print(s.longestsubstring("ababbbabc"))