import sys
import os

# Añadimos la carpeta padre ("universidad") a la ruta de búsqueda de Python
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Ahora ya podemos importar directamente desde la carpeta hermana
from funciones_externas.utils import leer_int, leer_float, crear_menu

import numpy as np

class MatrizFloat:
    """
    Clase que representa una matriz dinámica 1D/2D.

    Atributos de clase:
        TIPO_DATO #Tipo de dato por defecto (np.float32)

    Atributos de instancia (protegidos):
        matriz # Almacena la matriz (utilice numpy)
        nfil   # Almacena número de filas de la matriz (int)
        ncol   # Almacena número de columnas de la matriz (int)
    """

    TIPO_DATO = np.float32

    def __init__(self) -> None:
        """
        Inicializador. No recibe parámetros adicionales.
        Inicializa el atributo matriz con None y los atributos
        nfil y ncol a 0
        """
        self._matriz = None
        self._nfil: int = 0
        self._ncol: int = 0

    @classmethod
    def matriz_identidad(cls, n: int) -> MatrizFloat:
        """
        Método de clase que crea y devuelve una nueva
        instancia de MatrizFloat configurada como matriz
        identidad de tamaño n x n

        Parámetros:
            El tamaño n de la matriz

        Devuelve:
            Nueva instancia con matriz identidad creada
            (MatrizFloat)
        #NOTA: Utilice "eye" de numpy para crear la matriz identidad
        """
        if n > 0:
            nueva = cls()
            nueva._matriz = np.eye(n, dtype=cls.TIPO_DATO)
            nueva._nfil = n
            nueva._ncol = n
            return nueva
        else:
            return None
        
    @staticmethod
    def mismas_dimensiones(m1: MatrizFloat, m2: MatrizFloat) -> bool:
        """
        Método para comparar dimensiones.

        Parámetros:
            m1 #Primera matriz a comparar (MatrizFloat)
            m2 #Segunda matriz a comparar (MatrizFloat)

        Devuelve:
            bool: True si ambas matrices tienen el mismo número de
            filas y columnas, y False en caso contrario
            (o si alguna no está creada)
        """
        if m1 is None or m2 is None:
            return False

        if m1._matriz is None or m2._matriz is None:
            return False

        return m1._nfil == m2._nfil and m1._ncol == m2._ncol


    def crear_matriz2D(self, nFil: int, nCol: int) -> None:
        """
        Método para crear una matriz bidimensional de ceros.
        Asigna valores de filas y columnas según parámetros.

        Parámetros:
            nFil: Número de filas (int)
            nCol: Número de columnas (int)
        """
        if nFil > 0 and nCol > 0:
            self._matriz = np.zeros((nFil, nCol), dtype = MatrizFloat.TIPO_DATO)
            self._nfil = nFil
            self._ncol = nCol

    def crear_matriz1D(self, nElementos: int) -> None:
        """
        Método para crear una matriz unidimensional de ceros.
        Usa crear_matriz2D para asignar 1 fila y n columnas.

        Parámetros:
            nElementos: Número de elementos de la fila (int)
        """
        self.crear_matriz2D(1, nElementos)

    def existe(self) -> bool:
        """
        Método que verifica si matriz está creada y no está vacía

        Devuelve:
            True si existe, de lo contrario False
        """
        if self._matriz is not None and self._matriz.size > 0:
            return True
        else:
            return False

    def introducir(self) -> None:
        """
        Método que solicita por consola el valor numérico decimal
        para cada posición (i, j) de la matriz.
        Da error si se intenta introducir datos sin haber creado la
        matriz previamente.
        """
        if self.existe():
            for i in range(self._nfil):
                for j in range(self._ncol):
                    self._matriz[i,j] = leer_float(f"Introduce el valor para la fila {i+1} y columna {j+1}")
        else:
            print("Error: La matriz no se ha creado previamente")

    def mostrar(self) -> None:
        """
        Método para mostrar las dimensiones y los elementos de la
        matriz. Si la matriz no existe (existe () == False), muestra
        un mensaje advirtiéndolo
        """
        if self.existe():
            print(f"La dimension de la matiz es: {self._matriz.shape}")
            print(self._matriz)
        else:
            print("La matriz no existe")

        

    # ===========================================================
    # OPERACIONES ALGEBRAICAS
    # ===========================================================

    def sumar_matrices(self, otra_matriz: MatrizFloat) -> MatrizFloat:
        """
        Método que suma la matriz actual con otra matriz.

        Parámetros:
            otra_matriz: objeto de MatrizFloat con la matriz a sumar

        Devuelve:
            Un nuevo objeto MatrizFloat con la matriz resultante de
            la suma.
        #Nota: Las dimensiones de ambas matrices deben coincidir.
        """
        if (self.existe() and otra_matriz.existe()) and self.mismas_dimensiones(self, otra_matriz):
            suma = MatrizFloat()
            suma._matriz = self._matriz + otra_matriz._matriz
            suma._nfil = self._nfil
            suma._ncol = self._ncol
            return suma
        else:
            print("Error")

    def restar_matrices(self, otra_matriz: MatrizFloat) -> None:
        """
        Método que resta la matriz actual con otra matriz.

        Parámetros:
            otra_matriz: objeto de MatrizFloat con la matriz a restar

        Devuelve:
            Un nuevo objeto MatrizFloat con la matriz resultante de
            la resta.
        #Nota: Las dimensiones de ambas matrices deben coincidir.
        """
        if (self.existe() and otra_matriz.existe()) and self.mismas_dimensiones(self, otra_matriz):
            suma = MatrizFloat()
            suma._matriz = self._matriz - otra_matriz._matriz
            suma._nfil = self._nfil
            suma._ncol = self._ncol
            return suma
        else:
            print("Error")

def main():
    menu: list = [
        "Construir matriz 1D",
        "Construir matriz 2D",
        "Construir matriz identidad",
        "Introducir matriz",
        "Mostrar matriz",
        "Operaciones con matrices",
        "Terminar"
    ]
    sub_menu: list = ["Sumar Matrices", "Restar Matrices", "Volver"]

    matriz = MatrizFloat()
    matriz2 = MatrizFloat()

    while True:
        opcion = crear_menu(menu)

        if opcion == 1:
            nElementos = leer_int("Introduce un numero de columnas: ")
            matriz.crear_matriz1D(nElementos)
        elif opcion == 2:
            nFil = leer_int("Introduce un numero de filas: ")
            nCol = leer_int("Introduce un numero de columnas: ")
            matriz.crear_matriz2D(nFil, nCol)
        elif opcion == 3:
            n = leer_int("Introduce el tamaño de la matriz: ")
            nueva = MatrizFloat.matriz_identidad(n)
            if nueva is not None:
                matriz = nueva
        elif opcion == 4:
            matriz.introducir()
        elif opcion == 5:
            matriz.mostrar()
        elif opcion == 6:
            while True:
                sub_opcion = crear_menu(sub_menu)

                if sub_opcion == 1:
                    print("\n--- Segunda matriz para sumar ---")
                    nFil = leer_int("Introduce filas de la segunda matriz: ")
                    nCol = leer_int("Introduce columnas de la segunda matriz: ")
                    matriz2.crear_matriz2D(nFil, nCol)
                    matriz2.introducir()

                    suma = matriz.sumar_matrices(matriz2)
                    if suma is not None:
                        suma.mostrar()
                elif sub_opcion == 2:
                    print("\n--- Segunda matriz para restar ---")
                    nFil = leer_int("Introduce filas de la segunda matriz: ")
                    nCol = leer_int("Introduce columnas de la segunda matriz: ")
                    matriz2.crear_matriz2D(nFil, nCol)
                    matriz2.introducir()

                    resta = matriz.restar_matrices(matriz2)
                    if resta is not None:
                        resta.mostrar()
                elif sub_opcion == 3:
                    break
        elif opcion == 7:
            print("Programa terminado")
            break


if __name__ == "__main__":
    main()