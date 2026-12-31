class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        want = []
        run = []

        def dfs(i):
            if i >= len(nums):
                if run not in want:
                    want.append(run.copy())
                return

            run.append(nums[i])
            dfs(i + 1)
            run.pop()
            dfs(i + 1)

        dfs(0)
        return want