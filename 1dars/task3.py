class LibraryBook:
    def __init__(self, book_id: int, title: str, author: str):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

    def borrow(self) -> None:
        if not self.is_available:
            raise ValueError("Kitob allaqachon band qilingan.")

        self.is_available = False

    def return_book(self) -> None:
        if self.is_available:
            raise ValueError("Kitob hali olinmagan.")

        self.is_available = True

    def get_info(self) -> str:
        holat = "Mavjud" if self.is_available else "Band"

        return f'Kitob: "{self.title}" | Muallif: {self.author} | Holat: {holat}'


kitob = LibraryBook(101, "Sariq devni minib", "Xudoyberdi To'xtaboyev")

kitob.borrow()
print(kitob.get_info())

kitob.return_book()
print(kitob.get_info())