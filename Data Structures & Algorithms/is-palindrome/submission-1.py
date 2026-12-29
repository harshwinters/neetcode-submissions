class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""
        for i in s:
            if i.isalnum():
                cleaned += i
        cleaned = cleaned.lower()
        print(cleaned)
        front = 0
        end = len(cleaned) - 1
        for i in range(len(cleaned) // 2):
            if cleaned[front] != cleaned[end]:
                return False
            front += 1
            end -= 1
        return True