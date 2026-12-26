class Movie:
    def __init__(self, id: int, title: str, genre: str, duration: int, rating: float):
        if duration <= 0:
            raise ValueError("Davomiylik musbat bo'lishi kerak.")

        if not 0 <= rating <= 10:
            raise ValueError("Reyting 0 dan 10 gacha bo'lishi kerak.")

        self.id = id
        self.title = title
        self.genre = genre
        self.duration = duration
        self.rating = rating

    def update_rating(self, new_rating: float) -> None:
        if not 0 <= new_rating <= 10:
            raise ValueError("Reyting 0 dan 10 gacha bo'lishi kerak.")

        self.rating = new_rating

    def __str__(self) -> str:
        return (
            f"Film: {self.title} | "
            f"Janr: {self.genre} | "
            f"Davomiyligi: {self.duration} daqiqa | "
            f"Reyting: {self.rating}"
        )


film = Movie(1, "Titanic", "Drama", 195, 9.0)

film.update_rating(9.5)

print(film)