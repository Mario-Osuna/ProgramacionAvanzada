import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from book import Book
from user import User
from library import Library
from Funciones_Externas.utils import crear_menu, leer_cadena, leer_int, generar_id

def main():
    biblioteca = Library()
    libro1 = Book("Don Quijote de la Mancha", "Miguel de Cervantes")

    biblioteca.agregar_libros(libro1)

    menu: list = [
        "Añadir libro",
        "Eliminar libro",
        "Registrar usuario", 
        "Realizar prestamo",
        "Realizar devolucion",
        "Mostrar todos los libros",
        "Buscar un libro",
        "Salir"
    ]

    while True:
        opcion = crear_menu(menu)

        if opcion == 1:
            titulo = leer_cadena("Indique el titulo del libro")
            autor = leer_cadena("Indique el autor del libro")
            isbn = leer_cadena("Indique el ID del libro")

            nuevo_libro = Book(titulo, autor, isbn)
            biblioteca.agregar_libros(nuevo_libro)
        elif opcion == 2:
            biblioteca.eliminar_libros(leer_cadena("Indique el ID del libro"))
        elif opcion == 3:
            nombre = leer_cadena("Indique el nombre del usuario")
            id = leer_cadena("Indique el ID del usuario")

            nuevo_usuario = User(nombre, id)
            biblioteca.registrar_usuario(nuevo_usuario)
        elif opcion == 4:
            biblioteca.prestar_libros(leer_cadena("Indique el ID del libro"), leer_cadena("Indique el ID del usuario"))
        elif opcion == 5:
            biblioteca.devolver_libros(leer_cadena("Indique el ID del libro"), leer_cadena("Indique el ID del usuario"))
        elif opcion == 6:
            for libro in biblioteca.libros:
                print(libro)
        elif opcion == 7:
            buscar = leer_cadena("Que libro quiere buscar en el registro?: ")
            libro_buscado = biblioteca.buscar_libro(buscar)
            print(libro_buscado) if libro_buscado else print("El libro no ha sido encontrado")
        elif opcion == 8:
            print("Programa acabado")
            break

if __name__ == "__main__":
    main()