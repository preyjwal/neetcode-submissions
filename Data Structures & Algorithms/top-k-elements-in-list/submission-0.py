class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        for num in nums:
            counter[num] = counter.get(num, 0) + 1
        freq_arr = [[] for _ in range(len(nums) + 1)]
        for number, freq in counter.items(): 
            freq_arr[freq].append(number)
        ans = []
        for i in reversed(freq_arr):
            ans.extend(i)
            if len(ans) == k:
                return ans
        return ans





