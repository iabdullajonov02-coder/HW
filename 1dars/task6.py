class Flight:
    def __init__(self, flight_number: str, destination: str, capacity: int):
        if capacity <= 0:
            raise ValueError("Sig'im musbat bo'lishi kerak.")

        self.flight_number = flight_number
        self.destination = destination
        self.capacity = capacity
        self.passengers = []

    def add_passenger(self, name: str, seat: str) -> None:
        if len(self.passengers) >= self.capacity:
            raise ValueError("Reysda bo'sh joy qolmagan.")

        for passenger_name, passenger_seat in self.passengers:
            if passenger_name == name:
                raise ValueError("Bu yo'lovchi allaqachon qo'shilgan.")

            if passenger_seat == seat:
                raise ValueError("Bu joy boshqa yo'lovchiga tegishli.")

        self.passengers.append((name, seat))

    def remove_passenger(self, name: str) -> None:
        for passenger in self.passengers:
            if passenger[0] == name:
                self.passengers.remove(passenger)
                return

        raise ValueError("Yo'lovchi topilmadi.")

    def get_passenger_count(self) -> int:
        return len(self.passengers)

    def __str__(self) -> str:
        return (
            f"Reys: {self.flight_number} | "
            f"Manzil: {self.destination} | "
            f"Yo'lovchilar: {len(self.passengers)}/{self.capacity}"
        )


reys = Flight("HY123", "London", 150)

reys.add_passenger("Ali Karimov", "12A")
reys.add_passenger("Vali Usmonov", "12B")

print(reys.get_passenger_count())

reys.remove_passenger("Vali Usmonov")

print(reys)