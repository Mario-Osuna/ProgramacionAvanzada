from medico import Medico

class Ambulatorio:

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.__medico: list[Medico] = []

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip(): raise TypeError("El nombre no puede ser una cadena vacia de caracteres")
        self.__nombre = valor

    def anadir_medico(self, medico: Medico) -> None:
        if not isinstance(medico, Medico): raise ValueError("Error variable medico")
        if not medico in self.__medico:
            self.__medico.append(medico)

    def obtener_medico(self, i: int) -> Medico:
        if not isinstance(i, int) or i < 0 or i >= len(self.__medico): raise ValueError("Error variable numero entero")
        return self.__medico[i] #Habia puesto un bucle - for medico in self.__medico pero creo que no hace falta


    def num_medicos(self) -> int:
        return len(self.__medico)