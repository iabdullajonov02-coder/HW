class HotelRoom:
    def __init__(self, room_number: int, room_type: str, price_per_night: float):
        if price_per_night < 0:
            raise ValueError("Narx manfiy bo'lishi mumkin emas.")

        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.is_available = True

    def book(self) -> None:
        if not self.is_available:
            raise ValueError("Xona allaqachon band.")

        self.is_available = False

    def checkout(self) -> None:
        if self.is_available:
            raise ValueError("Xona band qilinmagan.")

        self.is_available = True

    def get_info(self) -> str:
        holat = "Bo'sh" if self.is_available else "Band"

        return (
            f"Xona {self.room_number} | "
            f"Turi: {self.room_type} | "
            f"Narx: {self.price_per_night} so'm | "
            f"Holat: {holat}"
        )


xona = HotelRoom(101, "Deluxe", 250000)

xona.book()
print(xona.get_info())

xona.checkout()
print(xona.get_info())