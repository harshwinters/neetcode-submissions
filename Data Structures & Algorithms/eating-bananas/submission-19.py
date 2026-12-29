class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) > h:
            return 0
        if len(piles) == h:
            return max(piles)
        if sum(piles) >= h:
            mink = sum(piles) // h
        else:
            mink = 1
        maxk = max(piles)
        want = []
        while mink <= maxk:
            midk = (mink + maxk) // 2
            total_hours = 0
            for i in piles:
                if i % midk == 0:
                    total_hours += i // midk
                else:
                    total_hours += (i // midk) + 1
            if total_hours <= h:
                want.append(midk)
                maxk = midk - 1
            else:
                mink = midk + 1
        return min(want)