class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        n = len(weights)
        def ship(cap):
            nonlocal days
            days_needed, load = 1, 0
            for w in weights:
                if load + w > cap:
                    days_needed += 1
                    load = 0
                load += w
            return days_needed <= days

            

        l, r = max(weights), sum(weights)
        while l < r:
            m = l + (r - l) // 2
            if ship(m):
                r = m
            else:
                l = m + 1

        return l

                    
                    

        