class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (n * 2) # if n = 2: [0,0,0,0]
        m = len(ans) 
        for i in range(m):
            ans[i] = nums[i % n]
        
        return ans
        