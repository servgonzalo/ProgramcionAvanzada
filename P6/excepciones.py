class Book:
    """Representa un libro dentro del sistema de la biblioteca."""

    def __init__(self, title: str, author: str, isbn: str, is_borrowed: bool = False) -> None:
        self._title = title
        self._author = author
        self._isbn = isbn
        self._is_borrowed = is_borrowed

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        self._title = value

    @property
    def author(self) -> str:
        return self._author

    @author.setter
    def author(self, value: str) -> None:
        self._author = value

    @property
    def isbn(self) -> str:
        return self._isbn  # Solo lectura (sin setter)

    @property
    def is_borrowed(self) -> bool:
        return self._is_borrowed

    @is_borrowed.setter
    def is_borrowed(self, value: bool) -> None:
        self._is_borrowed = value

    def __str__(self) -> str:
        status_str = "Prestado" if self._is_borrowed else "Disponible"
        return f"Libro: '{self._title}' | Autor: {self._author} | ISBN: {self._isbn} | Estado: {status_str}"