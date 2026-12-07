import re


class Time:
    """
    Clase que representa una hora en formato AM/PM o 24 horas.

    Atributos de clase:
    TIME_FORMATS  # p. ej.: ("AM", "PM", "24 HOURS")
    time_counts = 0  # Cuenta el número de objetos Time creados

    Atributos:
    # Los atributos deben ser privados y exponerse mediante property
    hours        # Guarda las horas (1 a 12 en AM/PM, 0 a 23 en 24 HOURS)
    minutes      # Guarda los minutos (0 a 59)
    seconds      # Guarda los segundos (0 a 59)
    time_format  # Guarda el formato: "AM", "PM" o "24 HOURS"
    """

    TIME_FORMATS = ("AM", "PM", "24 HOURS")
    time_counts = 0

    def __init__(self):
        """
        Inicializa los atributos a 0.
        Es el único método que se le pasa parámetros como ejemplo.
        """
        self.__hours: int = 0
        self.__minutes: int = 0
        self.__seconds: int = 0
        self.__time_format: str = ''
        self.__correcta = False
        Time.time_counts += 1

    def _assign_format(self, formato: str) -> bool:
        """
        Comprueba que time_format tiene un valor correcto y lo
        asigna al atributo correspondiente.
        Lo convierte a mayúsculas para evitar problemas de capitalización.

        Args:
        formato: cadena con el formato de hora ("AM", "PM" o "24 HOURS").

        Devuelve:
        True si el formato es correcto, False en caso contrario.
        """
        formato = formato.upper().strip()
        if formato in Time.TIME_FORMATS:
            self.__time_format = formato
            return True
        else:
            return False

    def is_24hour_format(self) -> bool:
        """
        Comprueba si el formato de la hora es "24 HOURS".

        Devuelve:
        True si formato es "24 HOURS", False en caso contrario.
        """
        return self.__time_format == "24 HOURS"

    def is_valid_time(self) -> bool:
        """
        Comprueba si la hora es correcta según el formato.

        Devuelve:
        True si la hora es correcta, False en caso contrario.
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

        Args:
        time_format: cadena con el formato de hora a comprobar.

        Devuelve:
        True si el formato es válido (AM, PM o 24 HOURS), False en caso contrario.
        """
        if not isinstance(time_format, str):
            return False
        return time_format.upper().strip() in Time.TIME_FORMATS

    def set_time(self, nHoras: int, nMinutos: int, nSegundos: int, Formato: str) -> bool:
        """
        Asigna una hora.

        Args:
        nHoras: horas (1 a 12 en AM/PM, 0 a 23 en 24 HOURS).
        nMinutos: minutos (0 a 59).
        nSegundos: segundos (0 a 59).
        Formato: formato ("AM", "PM" o "24 HOURS").

        Devuelve:
        True si la hora se pudo asignar correctamente, False en caso contrario.
        """
        if not self.is_valid_format(Formato):
            print("El formato ingresado no es valido")
            return False

        self._assign_format(Formato)
        self.__hours = nHoras
        self.__minutes = nMinutos
        self.__seconds = nSegundos

        if not self.is_valid_time():
            print("Los numeros introducidos en las Horas, minutos o segundos no son validos")
            self.__correcta = False
            return False

        self.__correcta = True
        return True

    def get_time(self) -> str:
        """
        Devuelve la hora actual del objeto.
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
        Crea una nueva instancia de Time a partir de una cadena.

        Args:
        time_string: cadena con la hora en el formato
        "HH:MM:SS FORMATO", donde FORMATO es AM, PM o 24 HOURS.

        Devuelve:
        Una instancia de Time con la hora leída.
        Si la cadena no es válida, muestra un mensaje.
        """
        if not isinstance(time_string, str):
            print("La cadena introducida no es valida")
            return None

        patron = r"^(\d{1,2}):(\d{2}):(\d{2})\s+(AM|PM|24 HOURS)$"
        coincidencia = re.match(patron, time_string.strip(), re.IGNORECASE)

        if not coincidencia:
            print("El formato de la cadena debe ser HH:MM:SS FORMATO")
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
        Devuelve el número de objetos de la clase que se han creado.

        Devuelve:
        Un número entero de objetos Time creados.
        """
        return cls.time_counts