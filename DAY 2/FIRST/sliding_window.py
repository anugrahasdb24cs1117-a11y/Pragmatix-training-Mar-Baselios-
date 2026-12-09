def longestRenewalWindow(days,k):
    left=0
    maxlength=0
     
    for right in range(len(days)):
        if days[right]-days[left]>k:
            left+=1
        maxlength=max(maxlength,right-left+1)
    return maxlength

print("longest  window:",longestRenewalWindow([1,3,5,7,9],4))