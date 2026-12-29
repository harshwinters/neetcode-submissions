class Solution:
    def maxArea(self, heights: List[int]) -> int:
        areas = []
        first = 0
        last = len(heights) - 1
        for i in range(len(heights)):
            areas.append((last - first) * min(heights[first], heights[last]))
            if heights[first] >= heights[last]:
                last -= 1
            else:
                first += 1
        return max(areas)