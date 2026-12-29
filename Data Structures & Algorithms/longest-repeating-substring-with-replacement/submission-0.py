class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hm = {}
        l = 0
        res = 0
        for r in range(len(s)):
            if s[r] not in hm:
                hm[s[r]] = 1
            else:
                hm[s[r]] += 1
            while (r - l + 1) - max(hm.values()) > k:
                hm[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res   