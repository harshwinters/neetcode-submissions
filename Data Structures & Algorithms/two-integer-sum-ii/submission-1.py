class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        first = 0
        last = len(numbers) - 1
        for i in range(len(numbers)):
            if numbers[first] + numbers[last] == target:
                return [first + 1, last + 1]
            if numbers[first] + numbers[last] > target:
                last -= 1
            elif numbers[first] + numbers[last] < target:
                first += 1