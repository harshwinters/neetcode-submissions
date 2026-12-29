class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for i in nums:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        
        sorted_values = dict(sorted(d.items(), key=lambda item: item[1]))
        final = list(sorted_values.keys())
        final.reverse()
        return final[:k]
        
        