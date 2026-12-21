class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = {}
        for s in strs:
            key = [0] * 26
            for char in s:
                i = ord(char) - ord("a")
                key[i] += 1
            h_key = tuple(key)
            if h_key not in hm:
                hm[h_key] = [s]
            else:
                hm[h_key].append(s)
        output = []
        for v in hm.values():
            output.append(v)
        return output
            
        