class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestProfit = 0
        bestNum = 0
        x = len(prices) - 1

        while x >= 0:
            if prices[x] > bestNum:
                bestNum = prices[x]
            elif (bestNum - prices[x]) > bestProfit:
                bestProfit = (bestNum - prices[x])

            x -= 1

        return bestProfit