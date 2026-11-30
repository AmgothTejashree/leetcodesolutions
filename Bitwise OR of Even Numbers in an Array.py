class Solution:
    def evenNumberBitwiseORs(self, nums: List[int]) -> int:
        ans=0
        for i in range(0,len(nums)):
            if nums[i]%2==0:
                ans|=nums[i]
        return ans

        
