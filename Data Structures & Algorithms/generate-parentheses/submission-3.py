class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        want = []

        def dfs(left, right, substring):
            if left == right == n:
                want.append(substring)
                return
            if left < n:
                substring += "("
                dfs(left + 1, right, substring)
                substring = substring[:-1]
            if left > right:
                substring += ")"
                dfs(left, right + 1, substring)
                substring = substring[:-1]
        
        dfs(0, 0, "")
        return want