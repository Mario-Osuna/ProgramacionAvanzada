# time_management.py

import re

class Time:
    """
    Clase que representa una hora en formato AM/PM o de 24 horas.

    Atributos de clase:
    TIME_FORMATS = ("AM", "PM", "24 HOURS")
    time_count = 0  # Cuenta el número de objetos Time creados

    Atributos de instancia:
    hours   # Almacena las horas (1 a 12 para AM/PM, 0 a 23 para 24 horas)
    minutes # Almacena los minutos (0 a 59)
    seconds # Almacena los segundos (0 a 59)
    format  # Almacena el formato de tiempo: "AM", "PM", "24 HOURS"
    """

    TIME_FORMATS = ("AM", "PM", "24 HOURS")
    time_count = 0

    def __init__(self):
        """Método para inicializar los atributos a 0."""
        self.hours = 0
        self.minutes = 0
        self.seconds = 0
        self.format = ''
        self.correcta = False
        Time.time_count += 1

    def __asign_format(self, pszFormat: str):
        """
        Verifica que pszFormat tiene un valor correcto y lo asigna a format.
        Convierte a mayúsculas para evitar problemas con la capitalización.
        """
        pszFormat = pszFormat.upper()
        if pszFormat in Time.TIME_FORMATS:
            self.format = pszFormat
            return True
        else:
            return False

    def __is_24hour_format(self):
        """
        Verifica si el formato de hora es "24 HOURS".
        True si el formato es "24 HOURS", False en caso contrario.
        """
        return self.format == "24 HOURS"

    def __is_valid_time(self):
        """
        Verifica si la hora es correcta según el formato.
        True si la hora es correcta, False en caso contrario.
        """
        if self.__is_24hour_format():
            valid_hours = 0 <= self.hours <= 23
        else:
            valid_hours = 1 <= self.hours <= 12

        valid_minutes = 0 <= self.minutes <= 59
        valid_seconds = 0 <= self.seconds <= 59

        return valid_hours and valid_minutes and valid_seconds

    def _set_time(self, nHoras: int, nMinutos: int, nSegundos: int, pszFormato: str) -> bool:
        """
        Asigna una hora a la clase.
        True si la hora pudo ser asignada correctamente, False en caso contrario.
        """
        if not self.__asign_format(pszFormato):
            print("Formato de hora inválido.")
            return False

        self.hours = nHoras
        self.minutes = nMinutos
        self.seconds = nSegundos

        if not self.__is_valid_time():
            print("Valores de hora inválidos según el formato.")
            return False

        self.correcta = True
        return True

    def _get_time(self) -> tuple:
        """
        Retorna la hora actual de la clase.
        tuple: (hours, minutes, seconds, format)
        """
        return (self.hours, self.minutes, self.seconds, self.format if self.correcta else None)

    @classmethod
    def cuantos_objetos(cls) -> int:
        return cls.time_count
    
    @classmethod
    def from_string(cls, time_string: str) -> Time:
        """
        Método de clase para crear un objeto Time a partir de una cadena.
        Args:
            time_string (str): Una cadena que representa la hora en el
            formato "HH:MM:SS FORMAT", donde FORMAT es AM, PM o 24 HOURS.
        Returns:
            Time: nuevo objeto Time con la hora parseada.
            Si la cadena de tiempo es inválida, imprime un mensaje y retorna None.
        """
        """
        Descomposición de la expresión regular
        r
        Indica que es una raw string o cadena sin procesar. Así, Python no interpreta las barras invertidas \ como escapes propios de las cadenas antes de pasarlas al motor de expresiones regulares.
        ^
        Indica el comienzo de la cadena. La coincidencia debe empezar al principio.

        (barra d{1,2})
        - barra d: un dígito decimal, como 0, 5 o 9.
        - {1,2}: entre uno y dos dígitos.
        - Los paréntesis (...) crean un grupo de captura.
        Ejemplos válidos para este grupo: 9, 09, 12.


        :
        Es un carácter literal: exige dos puntos entre las horas y los minutos.

        (barra d{2})
        Exige exactamente dos dígitos. Aparece dos veces en la expresión: una para los minutos y otra para los segundos.
        Por ejemplo: 05, 30, 59.


        barra s*
        - barra s: un carácter de espacio en blanco, como un espacio o un tabulador.
        - *: cero o más repeticiones.
        Por tanto, permite que haya cero, uno o varios espacios antes del indicador horario.


        (AM|PM|24 HOURS)?
        Aquí hay dos elementos importantes:
        - Los paréntesis capturan el texto del formato horario.
        - | significa «o»: acepta AM, PM o 24 HOURS.
        - ? indica que todo ese grupo es opcional: puede aparecer una vez o no aparecer.


        $
        Indica el final de la cadena. No debe quedar texto adicional después de la hora.        
        
        """
        pattern = r'^(\d{1,2}):(\d{2}):(\d{2})\s*(AM|PM|24 HOURS)?$'
        match = re.match(pattern, time_string, re.IGNORECASE)

        if match:
            hours_str, minutes_str, seconds_str, format_str = match.groups()

            hours = int(hours_str)
            minutes = int(minutes_str)
            seconds = int(seconds_str)
            format_str = (format_str or "24 HOURS").upper()

            new_time = cls()
            if new_time._set_time(hours, minutes, seconds, format_str):
                return new_time
            else:
                print("Hora inválida según el formato especificado.")
                return None
        else:
            print("El formato de la cadena de tiempo es inválido.")
            return None

    @staticmethod
    def is_valid_format(time_format: str) -> bool:
        """
        Método estático para verificar si un formato de hora es válido.
        time_format (str): El formato de hora a verificar.
        True si el formato es válido (AM, PM o 24 HOURS), False en caso contrario.
        """
        return time_format.upper() in Time.TIME_FORMATS

    @classmethod
    def get_time_count(cls):
        """
        Método de clase para obtener el número total de objetos Time creados.
        """
        return cls.time_count


def show_hour(time_obj: Time) -> str:
    """
    Función para mostrar la hora en una cadena con formato.
    time_obj (Time): El objeto Time del cual mostrar la hora.
    str: La hora formateada como cadena.
    """
    hours = f"{time_obj.hours:02}"
    minutes = f"{time_obj.minutes:02}"
    seconds = f"{time_obj.seconds:02}"
    format_str = time_obj.format

    return f"{hours}:{minutes}:{seconds} {format_str}"

def show_hour_12(time_obj: Time) -> str:
    """
    Función para mostrar la hora en una cadena con formato.
    time_obj (Time): El objeto Time del cual mostrar la hora.
    str: La hora formateada como cadena con formato 12 horas.
    """

    if time_obj.format != "24 HOURS":
        return show_hour(time_obj)
    
    hours = time_obj.hours

    if hours == 0:
        hours = 12
        format_str = "AM"
    elif hours < 12:
        format_str = "AM"
    elif hours == 12:
        format_str = "PM"
    else:
        hours -= 12
        format_str = "PM"

    hours = f"{hours:02}"
    minutes = f"{time_obj.minutes:02}"
    seconds = f"{time_obj.seconds:02}"

    return f"{hours}:{minutes}:{seconds} {format_str}"

def show_hour_24(time_obj: Time) -> str:
    """
    Función para mostrar la hora en una cadena con formato.
    time_obj (Time): El objeto Time del cual mostrar la hora.
    str: La hora formateada como cadena con formato 24 horas.
    """

    if time_obj.format == "24 HOURS":
        return show_hour(time_obj)
    
    hours = time_obj.hours

    if time_obj.format == "PM" and hours != 12:
        hours += 12
    elif time_obj.format == "AM" and hours == 12:
        hours = 0    
    
    hours = f"{hours:02}"
    minutes = f"{time_obj.minutes:02}"
    seconds = f"{time_obj.seconds:02}"
    format_str = "24 HOURS"

    return f"{hours}:{minutes}:{seconds} {format_str}"


def main():
    time_obj = None
    while True:
        print("\nMenú de opciones:")
        print("1. Introducir una nueva hora")
        print("2. Visualizar hora")
        print("3. Crear una hora a partir de una cadena (formato HH:MM:SS FORMAT)")
        print("4. Indicar el número de Objetos que se han creado")
        print("9. Terminar")

        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            formato = input("Ingrese el formato de hora (AM, PM o 24 HOURS): ")
            if not Time.is_valid_format(formato):
                print("Formato inválido. Intente nuevamente.")
                continue

            try:
                horas = int(input("Ingrese las horas: "))
                minutos = int(input("Ingrese los minutos: "))
                segundos = int(input("Ingrese los segundos: "))
            except ValueError:
                print("Entrada inválida. Por favor, ingrese números enteros.")
                continue

            time_obj = Time()
        
            if not time_obj._set_time(horas, minutos, segundos, formato):
                print("No se pudo establecer la hora. Verifique los valores ingresados.")
            else:
                print("Hora establecida correctamente.")

        elif opcion == '2':
            if not time_obj:
                print("Aún no se ha creado un objketo hora")
            elif not time_obj.correcta:
                print("La Hora no tiene un formato corrrecto")
            else:
                horas, minutos, segundos, formato = time_obj._get_time()
                print("La hora actual es:", horas , " ", minutos , " ", segundos , " ", formato)
                print("La hora actual es:", show_hour(time_obj))
                print("La hora actual en formato 12 es:", show_hour_12(time_obj))
                print("La hora actual en formato 24 es:", show_hour_24(time_obj))

        elif opcion == '3':
            cadena_hora = input("Ingrese la hora en formato 'HH:MM:SS FORMAT': ")
            new_time = Time.from_string(cadena_hora)
            if new_time:
                time_obj = new_time
                print("Hora establecida correctamente desde la cadena.")
            else:
                print("No se pudo crear la hora desde la cadena.")

        elif opcion == '4':
            print('Número de objetos creado', Time.cuantos_objetos())

        elif opcion == '9':
            print("Terminando el programa.")
            break

        else:
            print("Opción inválida. Por favor, seleccione una opción del 1 al 4.")


if __name__ == "__main__":
    main()