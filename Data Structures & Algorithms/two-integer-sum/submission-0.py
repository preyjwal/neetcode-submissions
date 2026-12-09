class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hs = {}
        for i in range(len(nums)):
            required_num = target - nums[i]
            if (required_num in hs):
                return [hs[required_num], i]
            hs[nums[i]] = i