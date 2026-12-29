class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if sum(piles) >= h:
            min_k = sum(piles) // h
        else:
            min_k = 1
        max_k = max(piles)
        want = []
        
        while min_k <= max_k:
            mid_k = (min_k + max_k) // 2
            
            total_hours = 0
            for i in piles:
                if i % mid_k == 0:
                    total_hours += i // mid_k
                else:
                    total_hours += (i // mid_k) + 1
            if total_hours <= h:
                want.append(mid_k)
                max_k = mid_k - 1
            else:
                min_k = mid_k + 1
                
        return min(want)