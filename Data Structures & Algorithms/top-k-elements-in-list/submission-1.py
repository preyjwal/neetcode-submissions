class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use a dict to cout the freq of each num 
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        freq = [[] for _ in range(len(nums) + 1)]
        for num, count in counts.items():
            freq[count].append(num)

        # working backwards add highest count lists until ans array == k
        ans = []
        for i in reversed(freq):
            ans.extend(i)
            if len(ans) == k:
                return ans
        return ans
