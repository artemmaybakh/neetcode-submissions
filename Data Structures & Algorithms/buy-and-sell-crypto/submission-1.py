class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = prices[0]
        right = prices[0]
        max_price = 0
        for i in range(1, len(prices)):
            if left > prices[i]:
                left = prices[i]
                right = prices[i]
            if right < prices[i]:
                right = prices[i]
            if max_price < right - left:
                max_price = right - left
            
            
        return max_price