class Solution:
    def threeSum(self, nums):
        n=len(nums)
        result=set()
        for i in range(n):
            for j in range(i+1,n):
                for k in range(j+1,n):
                    if nums[i]+nums[j]+nums[k]==0:
                        threesum=tuple(sorted([nums[i],nums[j],nums[k]]))
                        result.add(threesum)
        return[list(t) for t in result]
    
s=Solution()
print(s.threeSum([-1,0,1,2,-1,4]))
                        