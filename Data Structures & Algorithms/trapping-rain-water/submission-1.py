class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = [0] * len(height)
        suffix = [0] * len(height)
        suffix[len(height) - 1] = 0
        for j in range(1, len(height)):
            prefix[j] = max(prefix[j - 1], height[j - 1])
        for k in range (len(height) - 2, -1, -1):
            suffix[k] = max(suffix[k + 1], height[k + 1])
        total = 0
        for i in range(len(height)):
            water = max(0, min(prefix[i], suffix[i]) - height[i])
            total += water
        return total

            
            


