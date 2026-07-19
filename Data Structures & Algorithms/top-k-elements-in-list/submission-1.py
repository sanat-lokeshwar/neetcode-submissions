class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result={}    
        for num in nums:    
            if num not in result:
                result[num]=0
            result[num]+=1
        sorted_keys = sorted(result, key=lambda k: result[k], reverse=True)
        return sorted_keys[0:k]
        
