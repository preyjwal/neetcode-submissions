class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        hs = set(nums)
        for num in nums:
            if num - 1 in hs:
                continue
            seq_num = num 
            curr_len = 0 
            while seq_num in hs:
                curr_len += 1
                seq_num += 1
            if curr_len > max_len:
                max_len = curr_len
        return max_len
