class Solution:
    def specialArray(self, nums: list[int]) -> int:
        n = len(nums)
        freq = [0] * (n + 1)
        
        for num in nums:
            if num >= n:
                freq[n] += 1
            else:
                freq[num] += 1
                
        total = 0
        for x in range(n, 0, -1):
            total += freq[x]
            if total == x:
                return x
                
        return -1