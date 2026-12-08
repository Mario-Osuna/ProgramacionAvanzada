import re

class Time:
    """
    Clase que representa una hora en formato AM/PM o 24 horas.

    Atributos de clase:
        TIME_FORMATS (tuple): Formatos válidos ("AM", "PM", "24 HOURS").
        time_counts (int): Cuenta el número de objetos Time creados.
    """

    TIME_FORMATS = ("AM", "PM", "24 HOURS")
    time_counts = 0

    def __init__(self):
        """
        Inicializa los atributos a 0 e incrementa el contador de instancias.
        """
        self.__hours: int = 0
        self.__minutes: int = 0
        self.__seconds: int = 0
        self.__time_format: str = ""
        self.__correcta: bool = False
        Time.time_counts += 1

    @property
    def hours(self) -> int:
        """Devuelve las horas."""
        return self.__hours

    @property
    def minutes(self) -> int:
        """Devuelve los minutos."""
        return self.__minutes

    @property
    def seconds(self) -> int:
        """Devuelve los segundos."""
        return self.__seconds

    @property
    def time_format(self) -> str:
        """Devuelve el formato de hora."""
        return self.__time_format

    def _assign_format(self, formato: str) -> bool:
        """
        Comprueba que el formato tiene un valor correcto y lo asigna.
        """
        formato = formato.upper().strip()
        if formato in Time.TIME_FORMATS:
            self.__time_format = formato
            return True
        return False

    def is_24hour_format(self) -> bool:
        """
        Comprueba si el formato de la hora es "24 HOURS".
        """
        return self.__time_format == "24 HOURS"

    def is_valid_time(self) -> bool:
        """
        Comprueba si la hora es correcta según el formato establecido.
        """
        if self.is_24hour_format():
            valid_hours = 0 <= self.__hours <= 23
        else:
            valid_hours = 1 <= self.__hours <= 12

        valid_minutes = 0 <= self.__minutes <= 59
        valid_seconds = 0 <= self.__seconds <= 59

        return valid_hours and valid_minutes and valid_seconds

    def is_valid_format(self, time_format: str) -> bool:
        """
        Comprueba si un formato de hora dado es válido.
        """
        if not isinstance(time_format, str):
            return False
        return time_format.upper().strip() in Time.TIME_FORMATS

    def set_time(self, nHoras: int, nMinutos: int, nSegundos: int, Formato: str) -> bool:
        """
        Asigna una hora completa validando formato y rangos numéricos.
        """
        if not self.is_valid_format(Formato):
            print("El formato ingresado no es valido.")
            return False

        self._assign_format(Formato)
        self.__hours = nHoras
        self.__minutes = nMinutos
        self.__seconds = nSegundos

        if not self.is_valid_time():
            print("Los numeros introducidos en las horas, minutos o segundos no son validos.")
            self.__correcta = False
            return False

        self.__correcta = True
        return True

    def get_time(self) -> str:
        """
        Devuelve la hora actual formateada como cadena.
        """
        return f"{self.__hours:02d}:{self.__minutes:02d}:{self.__seconds:02d} {self.__time_format}"

    def __str__(self) -> str:
        """
        Permite imprimir directamente el objeto Time con print().
        """
        return self.get_time()

    @classmethod
    def from_string(cls, time_string: str):
        """
        Crea una nueva instancia de Time a partir de una cadena "HH:MM:SS FORMATO".
        """
        if not isinstance(time_string, str):
            print("La cadena introducida no es valida.")
            return None

        patron = r"^(\d{1,2}):(\d{2}):(\d{2})\s+(AM|PM|24 HOURS)$"
        coincidencia = re.match(patron, time_string.strip(), re.IGNORECASE)

        if not coincidencia:
            print("El formato de la cadena debe ser HH:MM:SS FORMATO (ej. 08:30:00 AM).")
            return None

        horas = int(coincidencia.group(1))
        minutos = int(coincidencia.group(2))
        segundos = int(coincidencia.group(3))
        formato = coincidencia.group(4).upper()

        nueva_hora = cls()
        if nueva_hora.set_time(horas, minutos, segundos, formato):
            return nueva_hora
        return None

    @classmethod
    def get_time_count(cls) -> int:
        """
        Devuelve el número total de objetos Time creados.
        """
        return cls.time_counts


def main():
    hora_actual: Time | None = None

    while True:
        print("\nMenu de opciones:")
        print("1. Introducir una nueva hora")
        print("2. Visualizar hora")
        print("3. Crear una hora a partir de una cadena (HH:MM:SS FORMATO)")
        print("4. Terminar")

        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            formato = input("Ingresa el formato (AM, PM, 24 HOURS): ")
            try:
                horas = int(input("Introduzca las horas: "))
                minutos = int(input("Introduzca los minutos: "))
                segundos = int(input("Introduzca los segundos: "))
            except ValueError:
                print("Error: horas, minutos y segundos deben ser numeros enteros.")
                continue

            nueva_hora = Time()
            if nueva_hora.set_time(horas, minutos, segundos, formato):
                hora_actual = nueva_hora
                print(f"Hora guardada correctamente: {hora_actual}")

        elif opcion == "2":
            if hora_actual is None:
                print("Aun no se ha introducido ninguna hora.")
            else:
                print(f"Hora actual: {hora_actual.get_time()}")

        elif opcion == "3":
            cadena = input("Introduce la hora (HH:MM:SS FORMATO): ")
            nueva_hora = Time.from_string(cadena)
            if nueva_hora is not None:
                hora_actual = nueva_hora
                print(f"Hora creada correctamente: {hora_actual}")

        elif opcion == "4":
            print(f"Total de objetos Time creados: {Time.get_time_count()}")
            print("Programa terminado.")
            break

        else:
            print("Opcion no valida. Elige entre 1 y 4.")


if __name__ == "__main__":
    main()