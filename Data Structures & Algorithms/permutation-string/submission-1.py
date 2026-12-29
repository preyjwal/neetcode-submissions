class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l = 0
        freq_s1 = [0] * 26
        for s in s1:
            i = ord(s) - ord("a")
            freq_s1[i] += 1
        freq_s2 = [0] * 26
        for r in range(len(s2)):
            r_index = ord(s2[r]) - ord("a")
            freq_s2[r_index] += 1
            while (r - l + 1) > len(s1):
                l_index = ord(s2[l]) - ord("a")
                freq_s2[l_index] -= 1
                l += 1
            if freq_s1 == freq_s2:
                return True
        return False