from paciente import Paciente
from citas import Citas
from excepciones import SinPacientesError, PeriodoCompletoError

class Medico:

    hora_periodo: list[str] = [
    "09:00", "09:30", "10:00", "10:30", "11:00", "11:30",
    "12:00", "12:30", "13:00", "13:30", "14:00", "14:30",
    "15:00", "15:30", "16:00", "16:30", "17:00", "17:30",
    "18:00", "18:30", "19:00", "19:30", "20:00", "20:30"
    ]

    def __init__(self, identif: str, nombre: str, horario: str):
        if not isinstance(identif, str): raise ValueError("El identificador debe de ser una cadena de caracteres")
        self.__identif = identif
        if not isinstance(nombre, str): raise ValueError("El nombre debe de ser una cadena de caracteres")
        self.nombre = nombre
        if not isinstance(horario, str) or not horario.strip(): raise ValueError("La hora debe de ser una cadena de texto que no este vacia")
        self.__periodos: list[Citas] = []
        self.horario = horario
        self.__pacientes: dict[str, Paciente] = {}

    @property
    def identif(self) -> str:
        return self.__identif

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def horario(self) -> str:
        return self.__horario

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str): raise ValueError("El nombre debe de ser una cadena de caracteres")
        self.__nombre = valor

    @horario.setter
    def horario(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El horario debe ser una cadena de caracteres")
        self.__horario = valor
        self.__periodos = []
        for hora in Medico.hora_periodo:
            self.__periodos.append(Citas(hora))

    def anadir_paciente(self, paciente: Paciente) -> None:
        if not isinstance(paciente, Paciente): raise ValueError("Error tipo de variable de Paciente")
        if paciente.identif in self.__pacientes:
            raise ValueError("El paciente ya esta registrado")
        self.__pacientes[paciente.identif] = paciente

    def obtener_paciente(self, id_paciente: str) -> Paciente | None:
        if not isinstance(id_paciente, str): raise ValueError("Error tipo de variable de ID del Paciente")
        if id_paciente in self.__pacientes:
            return self.__pacientes.get(id_paciente)
        else:
            return None

    def anadir_cita_paciente(self, hora: str, id_paciente: str) -> bool: #Intentar
            if not isinstance(hora, str) or not isinstance(id_paciente, str):
                raise ValueError("La hora y el identificador deben ser cadenas de texto")

            paciente = self.obtener_paciente(id_paciente)
            if paciente is None:
                return False

            for periodo in self.__periodos:
                if periodo.hora == hora:
                    try:
                        periodo.anadir_paciente(paciente)
                        return True
                    except PeriodoCompletoError:
                        return False

            return False

    def siguiente_cita(self) -> str:
        for periodo in self.__periodos:
            if periodo.num_pacientes_citados() > 0:
                try:
                    paciente = periodo.siguiente_paciente()
                    return f"Paciente: {paciente.identif} atendido a las {periodo.hora}"
                except SinPacientesError:
                    continue
        return "No existen más citas pendientes para este médico."

    def num_periodos(self) -> int:
        return len(self.__periodos)

    def num_pacientes(self) -> int:
        return len(self.__pacientes)

    def total_pacientes_citados(self) -> int:
        n = 0
        for periodo in self.__periodos:
            n += periodo.num_pacientes_citados()
        return n