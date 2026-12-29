class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        a=b=float('inf')
        for p in prices:
            if p<a:
                b=a
                a=p
            elif p<b:
                b=p
            cost=a+b
        if cost<=money:
            return money-cost
        else:
            return money