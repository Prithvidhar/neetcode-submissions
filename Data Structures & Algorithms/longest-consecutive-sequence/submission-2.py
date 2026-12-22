class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        theSet = set(nums)
        if nums == []: return 0
        ans = 0
        for i in theSet:
            count = 1
        # Finding the start
            if i - 1 in theSet: continue
            while i + count in theSet:
                ans = max(ans, count)
                count = count + 1
        return ans + 1


