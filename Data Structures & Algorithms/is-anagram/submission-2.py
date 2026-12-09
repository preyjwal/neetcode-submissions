class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        instances = [0] * 26
        for i in range(len(s)):
            index = ord(s[i]) - ord('a')
            instances[index] = instances[index] + 1
        for j in range(len(t)):
            index = ord(t[j]) - ord('a')
            instances[index] = instances[index] - 1
        for instance in instances:
            if(instance != 0):
                return False
        return True
            

        