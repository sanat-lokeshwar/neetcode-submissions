class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        seen = set(nums)
        max_length = 0

        for num in seen:
            # Only start counting if num is the beginning of a sequence
            if num - 1 not in seen:
                current = num
                current_length = 1

                while current + 1 in seen:
                    current += 1
                    current_length += 1

                max_length = max(max_length, current_length)

        return max_length