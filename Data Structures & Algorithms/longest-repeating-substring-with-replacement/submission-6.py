class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        start = 0
        end = start
        ans = 0
        while end < len(s):
            count[s[end]] = count[s[end]] + 1
            size = (end - start) +1
            #check replacement
            if(size - max(count.values()) > k):
                
                count[s[start]] = count[s[start]] - 1
                start = start + 1
            ans = max(ans, (end - start) +1)
            end = end + 1
            

        return ans
