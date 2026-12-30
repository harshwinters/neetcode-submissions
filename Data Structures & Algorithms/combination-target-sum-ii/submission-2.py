class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        want = []

        def dfs(i, run, sum_total):
            if sum_total == target:
                want.append(run.copy())
                return
            
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                if candidates[j] + sum_total > target:
                    return
                run.append(candidates[j])
                dfs(j + 1, run, candidates[j] + sum_total)
                run.pop()

        dfs(0, [], 0)
        return want