class ElectricProduct:
    def __init__(self, name, product_id, price, quantity):
        self.name = name
        self.product_id = product_id
        self.price = price
        self.quantity = quantity

    def total_cost(self):
        return self.price * self.quantity