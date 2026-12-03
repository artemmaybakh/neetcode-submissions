class Solution:
    def calculate_hours(self, piles, k):
        h = 0
        for el in piles:
            
            h += (el + k - 1) // k
            
        return h
    
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        start = 1
        end = max(piles)

        while start <= end:
            mid = (start + end) // 2
            hours = self.calculate_hours(piles, mid)

            if hours > h:
                start = mid + 1
            
            elif hours <= h:
                
                end = mid - 1
                
        return start