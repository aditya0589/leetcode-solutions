class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        coins.sort(reverse=True)
        count = 0
        for coin in coins:
            if amount >= coin:
                count += amount // coin
                amount %= coin

        return count if amount == 0 else -1
