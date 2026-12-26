class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Miqdor musbat bo'lishi kerak.")

        for index, item in enumerate(self.items):
            if item[0] == product:
                self.items[index] = (product, item[1] + quantity)
                return

        self.items.append((product, quantity))

    def remove_item(self, product: str) -> None:
        for item in self.items:
            if item[0] == product:
                self.items.remove(item)
                return

        raise ValueError("Mahsulot topilmadi.")

    def view_cart(self) -> None:
        print("Savatchadagi mahsulotlar:", self.items)

    def checkout(self, prices: dict[str, float]) -> float:
        total = 0

        for product, quantity in self.items:
            if product not in prices:
                raise ValueError(f"{product} mahsulotining narxi topilmadi.")

            if prices[product] < 0:
                raise ValueError("Mahsulot narxi manfiy bo'lishi mumkin emas.")

            total += prices[product] * quantity

        return total


savatcha = ShoppingCart()

savatcha.add_item("Olma", 3)
savatcha.add_item("Banan", 2)

savatcha.view_cart()

narxlar = {
    "Olma": 5000,
    "Banan": 7000
}

print("Umumiy summa:", savatcha.checkout(narxlar))