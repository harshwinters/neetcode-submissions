class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        dups = set()
        for i in nums:
            if i in dups:
                return i
            else:
                dups.add(i)