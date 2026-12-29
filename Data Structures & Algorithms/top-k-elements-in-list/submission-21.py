class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sample = {1:3, 2:2, 3:1}
        d = {}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]] += 1
            else:
                d[nums[i]] = 1
        
        sorted_d = dict(sorted(d.items(), key=lambda item: item[1]))

        l = list(sorted_d.keys())
        l.reverse()
 
        return l[:k]
        
        