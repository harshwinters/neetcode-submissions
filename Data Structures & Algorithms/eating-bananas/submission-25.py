class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if sum(piles) >= h:
            min_k = sum(piles) // h
        else:
            min_k = 1
        max_k = max(piles)
        want = max(piles)
        
        while min_k <= max_k:
            mid_k = (min_k + max_k) // 2
            
            total_hours = 0
            for i in piles:
                total_hours += math.ceil(float(i) / mid_k)
            if total_hours <= h:
                if min_k < want:
                    want = mid_k
                max_k = mid_k - 1
            else:
                min_k = mid_k + 1
        return want