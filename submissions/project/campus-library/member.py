class Member:
    def __init__(self, name, max_books=3):
        self.name = name

        if not 1 <= max_books <= 10:
            raise ValueError("max_books must be between 1 and 10")

        self.max_books = max_books
        self._books = []

    @property
    def books(self):
        return tuple(self._books)

    def can_borrow(self):
        return len(self._books) < self.max_books

    def record(self, item):
        self._books.append(item)