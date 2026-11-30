class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.prices_dict = {}
        
        for i in range(len(products)):
            product_id = products[i]
            product_price = prices[i]
            self.prices_dict[product_id] = product_price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        total_bill = 0
        for i in range(len(product)):
            item_id = product[i]
            quantity = amount[i]
            item_price = self.prices_dict[item_id]
            total_bill += item_price * quantity
            
        if self.customer_count % self.n == 0:
            discount_amount = total_bill * (self.discount / 100)
            total_bill = total_bill - discount_amount
            
        return float(total_bill)
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)