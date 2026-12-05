class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        e = len(nums) / 2
        for num in nums:
            if nums.count(num) > e:
                return num
                

            