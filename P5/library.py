from typing import List, Optional
from book import Book
from user import User

class Library:
    """Gestiona la colección de libros y los registros de usuarios de la biblioteca."""

    def __init__(self) -> None:
        self._books: List[Book] = []
        self._users: List[User] = []

    def add_book(self, book: Book) -> None:
        """Agrega un libro a la biblioteca."""
        self._books.append(book)

    def remove_book(self, isbn: str) -> bool:
        """Elimina un libro de la biblioteca buscando por su ISBN."""
        for book in self._books:
            if book.isbn == isbn:
                self._books.remove(book)
                return True
        return False

    def register_user(self, user: User) -> None:
        """Registra un nuevo usuario en la biblioteca."""
        self._users.append(user)

    def find_user(self, user_id: str) -> Optional[User]:
        """Busca un usuario por su ID."""
        for user in self._users:
            if user.user_id == user_id:
                return user
        return None

    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        """Busca un libro por su ISBN."""
        for book in self._books:
            if book.isbn == isbn:
                return book
        return None

    def borrow_book(self, user_id: str, isbn: str) -> str:
        """Realiza el préstamo de un libro a un usuario."""
        user = self.find_user(user_id)
        book = self.find_book_by_isbn(isbn)

        if not user:
            return "Error: Usuario no encontrado."
        if not book:
            return "Error: Libro no encontrado."
        if book.is_borrowed:
            return "Error: El libro ya se encuentra prestado."

        book.is_borrowed = True
        user.borrowed_books.append(book)
        return f"Éxito: El libro '{book.title}' ha sido prestado a {user.name}."

    def return_book(self, user_id: str, isbn: str) -> str:
        """Procesa la devolución de un libro por parte de un usuario."""
        user = self.find_user(user_id)
        book = self.find_book_by_isbn(isbn)

        if not user:
            return "Error: Usuario no encontrado."
        if not book:
            return "Error: Libro no encontrado."
        if book not in user.borrowed_books:
            return "Error: Este usuario no tiene registrado este préstamo."

        book.is_borrowed = False
        user.borrowed_books.remove(book)
        return f"Éxito: El libro '{book.title}' ha sido devuelto correctamente."

    def search_books(self, query: str) -> List[Book]:
        """Busca libros por título o autor (búsqueda parcial e insensible a mayúsculas)."""
        query_lower = query.lower()
        return [
            book for book in self._books 
            if query_lower in book.title.lower() or query_lower in book.author.lower()
        ]

    def get_all_books(self) -> List[Book]:
        """Devuelve todos los libros de la biblioteca."""
        return self._books