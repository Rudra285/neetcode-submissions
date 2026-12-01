class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        nums = set(nums)
        longest = 1
        for i in nums:

            if i - 1 not in nums:
                temp = 1
                while i + temp in nums:
                    temp += 1
                longest = max(longest, temp)
        
        return longest
            