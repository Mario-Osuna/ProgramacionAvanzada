from book import Book
from user import User

class Library:
    def __init__(self):
        self.__libros: list[Book] = []
        self.__usuarios: list[User] = []

    @property
    def libros(self) -> list[Book]:
        return self.__libros

    @property
    def usuarios(self) -> list[User]:
        return self.__usuarios

    def agregar_libros(self, libro: Book) -> None:
        if not isinstance(libro, Book):
            raise TypeError("Error")
        if not any(l.isbn == libro.isbn for l in self.libros):
            self.__libros.append(libro)

    def eliminar_libros(self, isbn: str) -> None:
        if not isinstance(isbn, str):
            raise TypeError("Error")
        for libro in self.libros:
            self.__libros.remove(libro) if libro.isbn.strip() == isbn.strip() else None

    def registrar_usuario(self, usuario: User) -> None:
        if not isinstance(usuario, User):
            raise TypeError("Error")
        if not any(u.id == usuario.id for u in self.usuarios):
            self.__usuarios.append(usuario)

    def prestar_libros(self, isbn: str, id: str) -> None:
            if not isinstance(isbn, str) or not isinstance(id, str):
                raise TypeError("Error")
            existe = False

            for usuario in self.usuarios:
                if usuario.id == id:
                    existe = True
                    break
            if existe == False:
                print("El usuario no esta registrado")
                return None
            
            for libro in self.libros:
                if isbn == libro.isbn and existe and libro.estado == False:
                    usuario.libros_prestados.append(libro)
                    libro.estado = True

    def devolver_libros(self, isbn: str, id: str) -> None:
        if not isinstance(isbn, str) or not isinstance(id, str):
            raise TypeError("Error")
        existe = False

        for usuario in self.usuarios:
            if usuario.id == id:
                existe = True
                break
        if existe == False:
            print("El usuario no esta registrado")
            return None
        
        for libro in self.libros:
            if isbn == libro.isbn and existe and libro.estado == True:
                usuario.libros_prestados.remove(libro)
                libro.estado = False

    def buscar_libro(self, buscar: str) -> Book | None:
        if not isinstance(buscar, str):
            raise TypeError("Error")
        for libro in self.libros:
            if buscar.strip().lower() == libro.titulo.strip().lower() or buscar.strip().lower() == libro.autor.strip().lower():
                return libro
        return None