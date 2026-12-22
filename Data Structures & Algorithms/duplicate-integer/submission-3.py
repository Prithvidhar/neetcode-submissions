class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        county = defaultdict(int)
        for i in nums:
            # print(county, county[i])
            if county[i] >=1:
                return True
            county[i] = county[i] + 1
        return False
        
        