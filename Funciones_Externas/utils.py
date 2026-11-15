def leer_int(mensaje: str = "Introduce un numero entero") -> int:
    """
    Función auxiliar que lee un número entero del teclado.
    Si se introduce un valor no válido, se solicita de nuevo.

    Parámetros:
        mensaje # El mensaje que se muestra al usuario
                # solicitando la entrada (str). Por defecto
                # "Introduce un número entero: "

    Devuelve:
        int: El valor entero introducido por el usuario.
    """
    while True:
        try:
            numero = int(input(mensaje))
            return numero
        except ValueError:
            print("El numero introducido no es valido")


def leer_float(mensaje: str = "Introduce un numero decimal") -> float:
    """
    Función auxiliar que solicita al usuario un número decimal.
    Si se introduce un valor no válido, se solicita de nuevo.

    Parámetros:
        mensaje # El mensaje que se muestra al usuario
                # solicitando la entrada (str). Por defecto
                # "Introduce un número decimal: "

    Devuelve:
        El valor decimal introducido por el usuario (float)
    """
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("El numero introducido no es valido")


def crear_menu(opciones_menu: list) -> int:
    """
    Función que muestra un menú de opciones y solicita al usuario
    que seleccione una opción válida.

    Parámetros:
        opciones_menu # lista de opciones a mostrar en el menú
                      # (list)

    Devuelve:
        El número de opción seleccionado por el usuario (int)
    """
    
    while True:
        print("\nMenu de opciones:")
        for i in range(len(opciones_menu)):
            print(f"{i+1}. {opciones_menu[i]}")

        opcion = leer_int("Elige una opcion: ")
        if 1 <= opcion <= len(opciones_menu):
            return opcion
        else:
            print("Seleccione una opcion valida")

       

        