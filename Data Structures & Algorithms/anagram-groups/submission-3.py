from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = defaultdict(list)
        for s in strs:
            key = [0] * 26
            for char in s:
                key[ord(char) - ord("a")] += 1
            h_key = tuple(key)
            hm[h_key].append(s)
        return list(hm.values())
            
        