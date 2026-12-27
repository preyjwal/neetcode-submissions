class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        hs = set(nums)
        for num in hs:
            if num - 1 in hs:
                continue
            else:
                curr_len = 1
                j = num
                while j + 1 in hs:
                    curr_len += 1
                    j += 1
                max_len = max(max_len, curr_len)
        return max_len
        