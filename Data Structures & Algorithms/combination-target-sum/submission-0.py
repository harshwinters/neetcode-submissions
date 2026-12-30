class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        want = []

        def dfs(i, run, total):
            if total == target:
                want.append(run.copy())
                return

            for j in range(i, len(nums)):
                if total + nums[j] > target:
                    return
                run.append(nums[j])
                dfs(j, run, total + nums[j])
                run.pop()
                
        dfs(0, [], 0)
        return want