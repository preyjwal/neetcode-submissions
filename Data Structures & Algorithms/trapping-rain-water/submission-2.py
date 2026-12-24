class Solution:
    def trap(self, height: List[int]) -> int:
        length = len(height)
        prefix = [0] * length
        suffix = [0] * length
        suffix[length - 1] = 0
        for j in range(1, length):
            prefix[j] = max(prefix[j - 1], height[j - 1])
        for k in range (length - 2, -1, -1):
            suffix[k] = max(suffix[k + 1], height[k + 1])
        total = 0
        for i in range(length):
            water = max(0, min(prefix[i], suffix[i]) - height[i])
            total += water
        return total

            
            


