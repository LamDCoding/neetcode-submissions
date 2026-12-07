class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        seen = {}

        for num in nums:
            seen[num] = True

        for candidate in range(len(nums) + 1):
            if candidate not in seen:
                return candidate