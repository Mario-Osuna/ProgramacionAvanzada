from paciente import Paciente
from excepciones import PeriodoCompletoError, SinPacientesError

class Citas:

    citas_por_periodo: int = 5

    def __init__(self, hora: str):
        if not isinstance(hora, str) or not hora.strip(): raise ValueError("La hora debe de ser una cadena de texto que no este vacia")
        self.__hora = hora
        self.__pacientes_citados: dict[str, Paciente] ={}

    @property
    def hora(self) -> str:
        return self.__hora

    def anadir_paciente(self, paciente: Paciente) -> None:
        if not isinstance(paciente, Paciente):
            raise TypeError("Error")
        if paciente.identif in self.__pacientes_citados:
            raise ValueError("No puedes añadir al mismo paciente 2 veces")
        if len(self.__pacientes_citados) < Citas.citas_por_periodo:
            self.__pacientes_citados[paciente.identif] = paciente
        else:
            raise PeriodoCompletoError("El periodo esta completo")

    def siguiente_paciente(self) -> Paciente:
        if not self.__pacientes_citados:
            raise SinPacientesError("No hay pacientes")
        primer_id = next(iter(self.__pacientes_citados))
        return self.__pacientes_citados.pop(primer_id)

    def num_pacientes_citados(self) -> int:
        return len(self.__pacientes_citados)

    @classmethod
    def asignar_citas_por_periodo(cls, n: int) -> None: #Creo que es None lo que debe devolver
        if not isinstance(n, int) or n <= 0:
            raise ValueError("Las citas deben de ser un numero entero y positivo")
        cls.citas_por_periodo = n