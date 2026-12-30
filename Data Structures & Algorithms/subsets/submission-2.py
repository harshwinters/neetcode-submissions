class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        want = []
        subset = []
        
        def dfs(i):
            if i >= len(nums):
                want.append(subset.copy())
                return
            subset.append(nums[i])
            dfs(i+1) # include above num
            subset.pop()
            dfs(i+1) # exclude above num

        dfs(0)
        return want