class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        dp_1 = [1] * len(nums)
        dp_2 = [1] * len(nums)
        res = [1] * len(nums)

        for i in range(1, len(nums)):
            dp_1[i] = nums[i - 1] * dp_1[i - 1]
        
        for i in range(len(nums) - 2, -1, -1):
            dp_2[i] = dp_2[i + 1] * nums[i + 1] 
        
        for i in range(len(nums)):
            res[i] = dp_1[i] * dp_2[i]
        
        return res