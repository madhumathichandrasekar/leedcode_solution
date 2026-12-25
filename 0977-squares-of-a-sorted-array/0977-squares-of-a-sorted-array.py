class Solution(object):
    def sortedSquares(self, nums):
        ans=[]

        for i in range(len(nums)):
            s=nums[i]**2
            ans.append(s)

        return sorted(ans)
        