class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        longest = 1
        temp = 1
        if not nums:
            return 0
            
        for i in range(1, len(nums)):
            if nums[i] - nums[i - 1] == 1:
                temp += 1
            elif nums[i] - nums[i - 1] == 0:
                continue
            else:
                longest = max(longest, temp)
                temp = 1
        
        return max(longest, temp)
            