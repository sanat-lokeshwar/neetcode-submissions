from math import prod
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result=[]
        left=0
        right=0
        for i in range(len(nums)):
            left=prod(nums[0:i])
            right=prod(nums[i+1:])
            pro=left*right
            result.append(pro)
        return result                