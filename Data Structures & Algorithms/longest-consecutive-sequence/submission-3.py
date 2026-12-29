class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        if len(numset) > 0:
            length = 1
        else:
            length = 0
        lengths = [length]
        sorted_nums = sorted(numset)
        print(sorted_nums)
        for i in range(1, len(sorted_nums)):
            if sorted_nums[i] == (sorted_nums[i - 1] + 1):
                length += 1
            else:
                lengths.append(length)
                length = 1
        lengths.append(length)
        print(lengths)
        return max(lengths)