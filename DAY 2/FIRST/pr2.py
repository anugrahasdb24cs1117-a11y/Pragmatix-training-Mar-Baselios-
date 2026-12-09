class Solution(object):
    def searchRange(self, nums, target):
        left=0
        right=len(nums)
        si=0
        se=0
        while left<right:
            mid=(left+right)//2
            for num in nums:
                if nums[mid]==target:
                    si=mid
                    if nums[si-1]==target:
                        si=si-1
                if nums[si+1]==target:
                    se=si+1
                if nums[mid]<target:
                    left=mid+1
                if nums[mid]>target:
                    right=mid-1
        return si,se
    
s=Solution()
print(s.searchRange([2,3,5,5,6,7],5))