import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from Funciones_Externas.utils import generar_id

class Book:

    def __init__(self, titulo: str, autor: str, isbn: str | None = None, estado: bool = False):
        self.titulo = titulo
        self.autor = autor
        self.estado = estado
        if isbn == None:
            self.__isbn = generar_id()
        else:
            self.__isbn = isbn[:8]

    @property
    def titulo(self) -> str:
        return self.__titulo

    @property
    def autor(self) -> str:
        return self.__autor

    @property
    def isbn(self) -> str:
        return self.__isbn

    @property
    def estado(self) -> bool:
        return self.__estado

    @titulo.setter
    def titulo(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("El titulo del libro debe de ser una cadena de caracteres")
        self.__titulo = valor.strip()

    @autor.setter
    def autor(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("El autor del libro debe de ser una cadena de caracteres")
        self.__autor = valor.strip()

    @estado.setter
    def estado(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise ValueError("Error")
        self.__estado = valor

    def __str__(self) -> str:
        return f"Titulo: {self.titulo} | Autor: {self.autor} | ISBN: {self.isbn} | Estado: {
            "Prestado" if self.estado else "Disponible"
            }"