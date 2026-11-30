class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.count = 1

    def getBill(self, product: list[int], amount: list[int]) -> float:
        bill = 0
        for i in range(len(product)):
            bill += self.prices[self.products.index(product[i])] * amount[i]

        if self.count % self.n == 0:
            bill *= 1 - (self.discount / 100)
        self.count += 1
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
