class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):

        # 每隔几位打折
        self.n = n
        # 折扣
        self.discount = discount

        self.product_price = {}
        for i in range(len(products)):
            self.product_price[products[i]] = prices[i]
        # 购买物品的顾客编号
        self.index = 1


    def getBill(self, product: list[int], amount: list[int]) -> float:

        n = len(product)

        total = 0
        for i in range(n):
            price = self.product_price[product[i]]
            mount = amount[i]
            total += price * mount

        if self.index % self.n == 0:
            total = total - total * (self.discount / 100)

        # 更新下一个顾客的编号
        self.index += 1

        return total
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)