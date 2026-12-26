class Course:
    def __init__(self, id: int, name: str, instructor: str):
        self.id = id
        self.name = name
        self.instructor = instructor
        self.students = []

    def add_student(self, student_id: int, first_name: str, last_name: str) -> None:
        for student in self.students:
            if student[0] == student_id:
                raise ValueError("Bu talaba allaqachon kursga qo'shilgan.")

        self.students.append((student_id, first_name, last_name))

    def remove_student(self, student_id: int) -> None:
        for student in self.students:
            if student[0] == student_id:
                self.students.remove(student)
                return

        raise ValueError("Talaba topilmadi.")

    def get_student_count(self) -> int:
        return len(self.students)

    def __str__(self) -> str:
        return (
            f"Kurs: {self.name} | "
            f"O'qituvchi: {self.instructor} | "
            f"Talabalar soni: {len(self.students)}"
        )


kurs = Course(101, "Python", "Olimov Rustam")

kurs.add_student(1, "Ali", "Karimov")
kurs.add_student(2, "Vali", "Usmonov")

print(kurs.get_student_count())

kurs.remove_student(1)

print(kurs)