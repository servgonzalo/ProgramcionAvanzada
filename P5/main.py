from book import Book
from user import User
from library import Library
from utils import generate_unique_id

def main() -> None:
    library = Library()
    Nuevolibro1 = Book("El Quijote", "Miguel de Cervantes", generate_unique_id())
    Nuevolibro2 = Book("El Quijote2", "Miguel de Cervantes2", generate_unique_id())
    library.add_book(Nuevolibro1)
    library.add_book(Nuevolibro2)
    libros_libreria = library.get_all_books()
    for libro in libros_libreria:
        print(libro)

    while True:
        print("\n=== MENÚ DE GESTIÓN DE BIBLIOTECA ===")
        print("1. Añadir libro")
        print("2. Eliminar libro")
        print("3. Registrar usuario")
        print("4. Realizar préstamo")
        print("5. Realizar devolución")
        print("6. Mostrar todos los libros")
        print("7. Buscar libros por título o autor")
        print("8. Salir")

        choice = input("Seleccione una opción (1-8): ").strip()

        if choice == "1":
            title = input("Título del libro: ")
            author = input("Autor del libro: ")
            isbn = generate_unique_id()
            book = Book(title, author, isbn)
            library.add_book(book)
            print(f"¡Libro añadido con éxito! ISBN generado: {isbn}")

        elif choice == "2":
            isbn = input("ISBN del libro a eliminar: ")
            if library.remove_book(isbn):
                print("Libro eliminado correctamente.")
            else:
                print("No se encontró ningún libro con ese ISBN.")

        elif choice == "3":
            name = input("Nombre del usuario: ")
            user_id = generate_unique_id()
            user = User(name, user_id)
            library.register_user(user)
            print(f"¡Usuario registrado con éxito! ID generado: {user_id}")

        elif choice == "4":
            user_id = input("ID del usuario: ")
            isbn = input("ISBN del libro: ")
            print(library.borrow_book(user_id, isbn))

        elif choice == "5":
            user_id = input("ID del usuario: ")
            isbn = input("ISBN del libro: ")
            print(library.return_book(user_id, isbn))

        elif choice == "6":
            books = library.get_all_books()
            if not books:
                print("No hay libros registrados en la biblioteca.")
            else:
                print("\n--- LISTADO DE LIBROS ---")
                for book in books:
                    print(book)

        elif choice == "7":
            query = input("Ingrese texto a buscar (título o autor): ")
            books = library.search_books(query)
            if not books:
                print("No se encontraron coincidencias.")
            else:
                print("\n--- RESULTADOS DE BÚSQUEDA ---")
                for book in books:
                    print(book)

        elif choice == "8":
            print("Saliendo del sistema de biblioteca. ¡Hasta pronto!")
            break
        else:
            print("Opción inválida. Por favor, elija un número del 1 al 8.")

if __name__ == "__main__":
    main()