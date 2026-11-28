class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        factors, prices = zip(*items)
        have = [0] * (len(items) + 1)  
        for factor in factors:
            have[factor] += 1
        deals = {factor: sum(have[factor::factor]) - 1 for factor in set(factors)} 
        cheapest = min(prices)
        copies = 0
        for price, factor in sorted((price, factor) for factor, price in items if price < 2 * cheapest):
            pairs = min(deals[factor], budget // price) 
            copies += 2 * pairs
            budget -= pairs * price
        return copies + budget // cheapest  