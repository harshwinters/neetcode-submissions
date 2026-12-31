class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        want = []
        substring = []

        def dfs(i, left, right, substring):
            if i >= 2*n:
                want.append(substring)
                return
            if left < n:
                substring += "("
                dfs(i + 1, left + 1, right, substring)
                substring = substring[:-1]
            if left > right:
                substring += ")"
                dfs(i + 1, left, right + 1, substring)
                substring = substring[:-1]
        
        dfs(0, 0, 0, "")
        return want