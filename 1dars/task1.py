class Student:
    def __init__(self, id: int, first_name: str, last_name: str):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.grades = []

    def get_full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def add_grade(self, grade: int) -> None:
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            raise ValueError("Baho 0 dan 100 gacha bo'lishi kerak.")

    def get_average(self) -> float:
        if not self.grades:
            return 0.0

        return sum(self.grades) / len(self.grades)

    def __str__(self) -> str:
        return f"Talaba: {self.get_full_name()} | ID: {self.id} | O'rtacha baho: {self.get_average()}"


talaba = Student(1, "Ali", "Karimov")

talaba.add_grade(90)
talaba.add_grade(80)

print(talaba.get_average())
print(talaba)