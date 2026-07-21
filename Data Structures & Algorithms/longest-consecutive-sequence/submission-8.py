class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        cur_len=1
        max_len=1
        if not nums:
            return 0
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            elif (nums[i]+1) in nums :
                cur_len+=1
                max_len=max(max_len,cur_len)
            else:
                cur_len=1
        return max_len