import re


class Time:
    """
    Clase que representa una hora en formato AM/PM o 24 horas.

    Atributos de clase:
    TIME_FORMATS  # p. ej.: ("AM", "PM", "24 HOURS")
    time_count = 0  # Cuenta el número de objetos Time creados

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


    def _assign_format(self, formato: str):
        """
        Comprueba que time_format tiene un valor correcto y lo
        asigna al atributo correspondiente.
        Lo convierte a mayúsculas para evitar problemas de capitalización.

        Args:
        time_format: cadena con el formato de hora ("AM", "PM" o "24 HOURS").

        Devuelve:
        True si el formato es correcto, False en caso contrario.
        """
        formato = formato.upper().strip()
        if formato in Time.TIME_FORMATS:
            self.__time_format = formato
            return True
        else:
            return False

    def is_24hour_format(self):
        """
        Comprueba si el formato de la hora es "24 HOURS".

        Devuelve:
        True si formato es "24 HOURS", False en caso contrario.
        """
        return self.__time_format == "24 HOURS"


    def is_valid_time(self):
        """
        Comprueba si la hora es correcta según el formato.

        Devuelve:
        True si la hora es correcta, False en caso contrario.
        """
        if self.is_24hour_format():
            valid_hours = 0 <= self.__hours <= 24
        else:
            valid_hours = 0 <= self.__hours <= 12

        valid_minutes = 0 <= self.__minutes <= 59
        valid_seconds = 0 <= self.__seconds <= 59

        return valid_hours and valid_minutes and valid_seconds

    def set_time(self, nHoras: int, nMinutos: int, nSegundos: int, Formato: str):
        """
        Asigna una hora.

        Args:
        hours: horas (1 a 12 en AM/PM, 0 a 23 en 24 HOURS).
        minutes: minutos (0 a 59).
        seconds: segundos (0 a 59).
        time_format: formato ("AM", "PM" o "24 HOURS").

        Devuelve:
        True si la hora se pudo asignar correctamente, False en caso contrario.
        """
        if not self.is_valid_format():
            print("El formato ingresado no es valido")
            return False

        self.__hours = nHoras
        self.__minutes = nMinutos
        self.__seconds = nSegundos

        if not self.is_valid_time():
            print("Los numeros introducidos en las Horas, minutos o segundos no son validos")
            return False

        self.__correcta = True
        return True
        

    def get_time(...):
        """
        Devuelve la hora actual del objeto.
        """
        pass

    def from_string(...):
        """
        Crea una nueva instancia de Time a partir de una cadena.

        Args:
        time_string: cadena con la hora en el formato
        "HH:MM:SS FORMATO", donde FORMATO es AM, PM o 24 HOURS.

        Devuelve:
        Una instancia de Time con la hora leída.
        Si la cadena no es válida, muestra un mensaje.
        """
        pass

    def is_valid_format(...):
        """
        Comprueba si un formato de hora dado es válido.

        Args:
        time_format: cadena con el formato de hora a comprobar.

        Devuelve:
        True si el formato es válido (AM, PM o 24 HOURS), False en caso contrario.
        """
        pass

    def get_time_count(...):
        """
        Devuelve el número de objetos de la clase que se han creado.

        Devuelve:
        Un número entero de objetos Time creados.
        """
        pass

def main():

    while True:
        print("\nMenu de opciones:")
        print("1. Introducir una nueva hora")
        print("2. Visualizar hora")
        print("3. Crear una hora a artir de una cadena (HH:MM:SS FORMATO)")
        print("4. Terminar")

        opcion = input("Elige una opcion:")

        if opcion == '1':
            format=input("Ingresa el formato (AM, PM, 24 HOURS): ")
            if not Time._assign_format(format):
                print("El formato ingresado no es valido")
                continue

            try:
                horas=input("Introduzca una hora valida")
                minutos=input("Introduzca minutos validos")
                segundos=input("Introduzca segundos validos")
            except ValueError:
                print("Los datos introducidos son incorrectos")
                continue




