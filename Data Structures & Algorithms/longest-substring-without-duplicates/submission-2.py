class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        l, r = 0, 0
        hs = set()
        while r < len(s):
            if s[r] not in hs:
                hs.add(s[r])
                r += 1
                max_len = max(max_len, r - l)
            else:
                hs.remove(s[l])
                l += 1
        return max_len
