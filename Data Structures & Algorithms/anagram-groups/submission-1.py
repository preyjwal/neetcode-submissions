class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = {}

        for str in strs:
            freq_arr = [0] * 26
            for c in str:
                index = ord(c) - ord('a')
                freq_arr[index] += 1
            key = tuple(freq_arr)
            if key not in hm:
                hm[key] = [str]
            else:
                hm[key].append(str)
        return list(hm.values())


