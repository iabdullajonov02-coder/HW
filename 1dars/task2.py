class BankAccount:
    def __init__(self, account_number: str, owner: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Balans manfiy bo'lishi mumkin emas.")

        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Kiritiladigan pul musbat bo'lishi kerak.")

        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Yechiladigan pul musbat bo'lishi kerak.")

        if amount > self.balance:
            raise ValueError("Hisobda mablag' yetarli emas.")

        self.balance -= amount

    def get_balance(self) -> float:
        return self.balance

    def __str__(self) -> str:
        return f"Hisob: {self.account_number} | Egasi: {self.owner} | Balans: {self.balance} so'm"


hisob = BankAccount("12345", "Ali Karimov")

hisob.deposit(500000)
hisob.withdraw(200000)

print(hisob.get_balance())
print(hisob)