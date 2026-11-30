class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        
        rs = [0] * 2 * len(nums)
        for i in range(len(nums)):

            rs[i] = nums[i]
            rs[i + len(nums)] = nums[i]

        return rs
        