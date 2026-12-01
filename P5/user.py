from typing import List
from book import Book

class User:
    """Representa a un usuario registrado en la biblioteca."""

    def __init__(self, name: str, user_id: str) -> None:
        self._name = name
        self._id = user_id
        self._borrowed_books: List[Book] = []

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = value

    @property
    def user_id(self) -> str:
        return self._id

    @user_id.setter
    def user_id(self, value: str) -> None:
        self._id = value

    @property
    def borrowed_books(self) -> List[Book]:
        return self._borrowed_books

    @borrowed_books.setter
    def borrowed_books(self, value: List[Book]) -> None:
        self._borrowed_books = value

    def __str__(self) -> str:
        books_titles = ", ".join([book.title for book in self._borrowed_books]) if self._borrowed_books else "Ninguno"
        return f"Usuario: {self._name} | ID: {self._id} | Libros prestados: {books_titles}"