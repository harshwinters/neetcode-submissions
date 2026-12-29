class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1 = {}
        d2 = {}
        self.helper(s, d1)
        self.helper(t, d2)
        if d1 == d2:
            return True
        return False
    
    def helper(self, s: str, d: dict) -> None:
        for letter in s:
            if letter in d:
                    d[letter] += 1
            else:
                d[letter] = 1