class Order:
    def __init__(self, id: int, customer_name: str):
        self.id = id
        self.customer_name = customer_name
        self.items = []
        self.total_price = 0.0

    def add_item(self, product: str, price: float, quantity: int) -> None:
        if price < 0:
            raise ValueError("Narx manfiy bo'lishi mumkin emas.")

        if quantity <= 0:
            raise ValueError("Miqdor musbat bo'lishi kerak.")

        self.items.append((product, price, quantity))
        self.calculate_total()

    def remove_item(self, product: str) -> None:
        old_length = len(self.items)

        self.items = [
            item for item in self.items
            if item[0] != product
        ]

        if len(self.items) == old_length:
            raise ValueError("Mahsulot topilmadi.")

        self.calculate_total()

    def calculate_total(self) -> float:
        self.total_price = sum(
            price * quantity
            for product, price, quantity in self.items
        )

        return self.total_price

    def __str__(self) -> str:
        return (
            f"Buyurtma #{self.id} | "
            f"Xaridor: {self.customer_name} | "
            f"Jami: {self.total_price} so'm"
        )


buyurtma = Order(1, "Javohir Karimov")

buyurtma.add_item("Olma", 5000, 3)
buyurtma.add_item("Banan", 7000, 2)

print(buyurtma.calculate_total())

buyurtma.remove_item("Banan")

print(buyurtma)