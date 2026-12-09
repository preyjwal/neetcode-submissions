class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = {}
        for i in range(len(strs)):
            arr = [0] * 26 
            for j in range(len(strs[i])):
                arr_index = ord(strs[i][j]) - ord('a')
                arr[arr_index] = arr[arr_index] + 1
            # use the arr as key and add the str as value
            key = tuple(arr)
            if key not in hm:
                hm[key] = [strs[i]]
            else:
                hm[key].append(strs[i])
        return list(hm.values())
                

        