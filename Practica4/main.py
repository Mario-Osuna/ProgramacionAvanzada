import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Practica2.time_management import Time
from Funciones_Externas.utils import crear_menu, leer_cadena, leer_int
from Practica2.time_management import Time, show_hour

class Ficha:
    """
    Atributos (decida cómo deben declararse: privados o protegidos):
    • nombre: nombre de la persona (cadena de texto).
    • edad: edad de la persona (entero).
    • nacio: hora de nacimiento, usando la clase Time de la práctica 2.

    Métodos a implementar:
    • __init__: inicializará sus atributos y tendrá como argumentos por defecto una
    cadena vacía ("") para el nombre, 0 para la edad y 12:00:00 AM para la hora.
    • Utilice decoradores para atributos privados.
    • visualizar(): permitirá visualizar los datos del objeto y se redefinirá en las clases
    derivadas.
    """

    def __init__(self, nombre: str = "", edad: int = 0, nacio: Time = None):
        self.nombre = nombre
        self.edad = edad
        if nacio is None:
            hora_defecto = Time()
            hora_defecto._set_time(12, 0, 0, "AM")
            self.nacio: Time = hora_defecto
        else:
            self.nacio: Time = nacio

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def edad(self) -> int:
        return self.__edad

    @property
    def nacio(self) -> Time:
        return self.__nacio

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("El nombre debe de ser un texto")
        self.__nombre = valor.strip()

    @edad.setter
    def edad(self, valor: int) -> None:
        if not isinstance(valor, int):
            raise ValueError("La edad debe de ser un numero entero positivo")
        elif valor < 0:
            raise ValueError("La edad debe de ser un numero entero positivo")
        else:
            self.__edad = valor

    @nacio.setter
    def nacio(self, valor: Time) -> None:
        if not isinstance(valor, Time):
            raise ValueError("La fecha de nacimiento debe de ser una variable de tipo Time")
        self.__nacio = valor

    def visualizar(self) -> None:
        print(f"Nombre: {self.nombre}\nEdad: {self.edad}\nFecha Nacimiento:{show_hour(self.nacio)}")

class Empleado(Ficha):

    def __init__(self, nombre: str = "", edad: int = 0, nacio: Time = None, categoria: str = "", antiguedad: int = 0):
        self.categoria = categoria
        self.antiguedad = antiguedad

        super().__init__(nombre, edad, nacio)

    @property
    def categoria(self) -> str:
        return self.__categoria

    @property
    def antiguedad(self) -> int:
        return self.__antiguedad

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("La categoria debe de ser una cadena de texto")
        self.__categoria = valor.strip()

    @antiguedad.setter
    def antiguedad(self, valor: int) -> None:
        if not isinstance(valor, int):
            raise ValueError("La antiguedad debe de ser un numero entero positivo")
        elif valor < 0:
            raise ValueError("La antiguedad debe de ser un numero entero positivo")
        else: 
            self.__antiguedad = valor

    def visualizar(self):
        super().visualizar()
        print(f"Categoria: {self.categoria}\nAntiguedad: {self.antiguedad}")

class Cliente(Ficha):
    def __init__(self, nombre: str = "", edad: int = 0, nacio: Time = None, dni: str = ""):
        super().__init__(nombre, edad, nacio)

        self.dni = dni

    @property
    def dni(self) -> str:
        return self.__dni

    @dni.setter
    def dni(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise TypeError("El dni debe de ser un texto")
        self.__dni = valor.strip().upper()

    def visualizar(self):
        super().visualizar()
        print(f"DNI: {self.dni}")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Cliente):
            return False
        return self.dni == other.dni #Si son iguales devuelve True si son distintos devuelve False

class RegistroDiario:
    def __init__(self, personas: list = None):
        if personas is None:
            self.personas = []
        else:
            self.personas = personas

    @property
    def personas(self) -> list:
        return self.__personas

    @personas.setter
    def personas(self, valor: list) -> None:
        if not isinstance(valor, list):
            raise TypeError("Error")
        for i in valor:
            if not isinstance(i, Ficha):
                raise TypeError("Error")
        self.__personas = valor

    def agregar_persona(self, persona: Ficha) -> None:
        if not (isinstance(persona, Cliente) or isinstance(persona, Empleado)):
            raise TypeError("Error: debe de ser un Cliente o un Empleado")
        if isinstance(persona, Cliente) and persona in self.personas:
            return
        self.personas.append(persona)

    def visualizar_registro(self) -> None:
        for persona in self.personas:
            persona.visualizar()

    def visualizar_empleados(self) -> None:
        existe = False
        for persona in self.personas:
            if self.es_empleado(persona):
                persona.visualizar()
                existe = True
        if not existe:
            print("No hay ningun empleado en el registro")

    def es_empleado(self, persona: Ficha) -> bool:
        if isinstance(persona, Empleado):
            return True
        else:
            return False

    def __getitem__(self, indice: int) -> None:
        return self.personas[indice]

    def __add__(self, otro: "RegistroDiario") -> "RegistroDiario":
        if not isinstance(otro, RegistroDiario):
            raise TypeError("Error")
        nuevo_registro = RegistroDiario()
        for persona in self.personas:
            nuevo_registro.agregar_persona(persona)
        for persona in otro.personas:
            nuevo_registro.agregar_persona(persona)
        return nuevo_registro

def main():
    registro_principal = RegistroDiario()
    registro_secundario = RegistroDiario()

    menu: list = [
        "Introducir empleado",
        "Introducir cliente",
        "Buscar por nombre (y edad)",
        "Mostrar registro diario",
        "Mostrar empleados",
        "Visualizar persona por indice",
        "Combinar registos diarios",
        "Salir"
    ]

    def leer_hora() -> Time:
        nueva_hora = Time()

        while True:
            h = leer_int("Introduce la hora de nacimiento: ")
            m = leer_int("Introduce los minutos: ")
            s = leer_int("Introduce los segundos: ")
            time_format = leer_cadena("Elige el formato entre AM, PM y 24 HOURS: ").strip().upper()
            if nueva_hora._set_time(h, m, s, time_format):
                return nueva_hora
            print("Hora no válida")

    while True:
        opcion = crear_menu(menu)

        if opcion == 1:
            nueva_persona = Empleado()
            nueva_persona.nombre = leer_cadena("Indique el nombre de la persona: ")
            nueva_persona.edad = leer_int("Escriba la edad de la persona: ")
            nueva_persona.nacio = leer_hora()
            nueva_persona.categoria = leer_cadena("Introduzca la categoria del empleado: ")
            nueva_persona.antiguedad = leer_int("Indique los años de antiguedad del empleado: ")

            registro_principal.agregar_persona(nueva_persona)
        elif opcion == 2:
            nuevo_cliente = Cliente()
            nuevo_cliente.nombre = leer_cadena("Indique el nombre de la persona: ")
            nuevo_cliente.edad = leer_int("Escriba la edad de la persona: ")
            nuevo_cliente.nacio = leer_hora()
            nuevo_cliente.dni = leer_cadena("Indique el DNI del cliente: ")

            registro_principal.agregar_persona(nuevo_cliente)
        elif opcion == 3:
            nombre_buscado = leer_cadena("Introduce el nombre de la persona a buscar: ")
            edad_buscada = leer_int("Introduce la edad de la persona a buscar: ")
            encontrado = False

            for persona in registro_principal.personas:
                if persona.nombre.lower() == nombre_buscado.lower() and persona.edad == edad_buscada:
                    persona.visualizar()
                    encontrado = True
            if not encontrado:
                print("No se ha encontrado en el registro a la persona indicada")
        elif opcion == 4:
            registro_principal.visualizar_registro()
        elif opcion == 5:
            registro_principal.visualizar_empleados()
        elif opcion == 6:
            indice = leer_int("Escribe el numero de la persona que quieres ver en el registro: ")
            if indice < 0 or indice >= len(registro_principal.personas):
                print("No hay ese numero de personas en el registro")
            else:
                registro_principal[indice].visualizar()
        elif opcion == 7: #Esta muy mal explicado creo que es esto lo que quiere que haga
            nuevo_registro = registro_principal + registro_secundario #Con el "+" estoy llamando al metodo magico __add__
        elif opcion == 8:
            print("Programa terminado")
            break

if __name__ == "__main__":
    main()