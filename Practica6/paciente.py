from abc import ABC, abstractmethod

class Paciente(ABC):

    def __init__(self, identif: str):
        self.__identif = identif

    @property
    def identif(self) -> str:
        return self.__identif

    @abstractmethod
    def tipo(self) -> str:
        pass

class Adulto(Paciente):

    def __init__(self, identif: str, en_activo: bool | None = None):
        super().__init__(identif)
        self.__en_activo = en_activo

    def tipo(self) -> str:
        return "Es adulto"

    def esta_activo(self) -> bool:
        return True if self.__en_activo else False

class Infantil(Paciente):

    def __init__(self, identif: str, edad: int, sexo: str):
        super().__init__(identif)
        if not isinstance(edad, int) or edad < 0:
            raise ValueError("La edad debe de ser un numero entero positivo")
        self.__edad = edad
        self.__sexo = sexo

    def tipo(self) -> str:
        return "Es infantil"

    def es_varon(self) -> bool:
        if self.__sexo.strip().lower() == "masculino":
            return True
        else:
            return False