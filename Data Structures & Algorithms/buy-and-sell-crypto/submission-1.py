class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mn=float('inf')
        mx_profit=0
        for i in range(len(prices)):
            if prices[i]<mn:
                mn=prices[i]
            else:
                profit=prices[i]-mn
                mx_profit=max(mx_profit,profit)
        return mx_profit