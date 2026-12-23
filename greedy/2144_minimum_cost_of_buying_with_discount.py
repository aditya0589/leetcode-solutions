class Solution:
    def minimumCost(self, cost: list[int]) -> int:
        cost.sort(reverse=True)
        price = 0
        count = 0
        for candy in cost:
            price += candy
            count += 1

            if count > 2:
                price -= candy
                count = 0

        return price
