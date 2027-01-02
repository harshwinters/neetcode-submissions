class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        want = []
        mapping = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

        def dfs(i, substring):
            if i >= len(digits):
                want.append(substring)
                return
            
            for j in range(i, len(digits)):
                if j > i:
                    continue
                letters = mapping[digits[j]]
                for l in letters:
                    substring += l
                    dfs(i + 1, substring)
                    substring = substring[:-1]
        
        dfs(0, "")
        if want == [""]:
            return []
        return want