import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from Funciones_Externas.utils import generar_id

class User:

    def __init__(self, nombre: str | None = None, id: str | None = None, libros_prestados: list | None = None):
        self.__nombre = nombre
        self.__id = generar_id() if not id else id #Esta bien escrita esta expresion?
        self.__libros_prestados = [] if libros_prestados is None else libros_prestados #Esta bien escrita esta expresion?

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def id(self) -> str:
        return self.__id

    @property
    def libros_prestados(self) -> list:
        return self.__libros_prestados

    def __str__(self) -> str:
        titulos = ", ".join(libro.titulo for libro in self.libros_prestados) if self.libros_prestados else "Ninguno"
        return f"Nombre: {self.nombre} | ID: {self.id} | Libros Prestados: {titulos}"