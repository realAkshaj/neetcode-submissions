class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        hmap = {}
        n = len(nums)
        for num in nums:
            hmap[num] = 1 + hmap.get(num,0)
            if hmap[num] > n/2:
                return num
        

        

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # counts = {}
        # n = len(nums)
        # for num in nums:
        #     counts[num] = counts.get(num,0) + 1
        #     if counts[num] > n/2:
        #         return num
        

        