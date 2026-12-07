from functools import reduce, wraps

add = lambda *args: sum(args)
subtract = lambda *args: reduce(lambda a, b: a - b, args)
multiply = lambda *args: reduce(lambda a, b: a * b, args)
divide = lambda *args: reduce(lambda a, b: a / b, args)

def operation_logger(func):
    @wraps(func)
    def wrapper(*arg, **kwargs): #Recoge todos los argumentos en una tupla llamada args
        operation = arg[0] if arg else None #En el argumento[0] viene el nombre de la operacion por eso lo separo
        inputs = arg[1:] #En los demas argumentos vienen los numeros con los que se va a trabajar por lo que
                         #utilizamos un slice de tuplas para abarcar todos los numeros de entrada
        nombres = { #Diccionario de nombres para las funciones lambda ya que python no les pone nombre
            add: "add",
            subtract: "subtract",
            multiply: "multiply",
            divide: "divide"
        }

        op_name = nombres.get(operation, "desconocida")

        resultado = func(*arg, **kwargs)
        print(f"Operación: {op_name} | Entradas: {inputs} | Resultado: {resultado}")
        return resultado
    return wrapper

@operation_logger
def math_operation(operation, *args, **kwargs):
    """Ejecuta una operación matemática sobre un número variable de argumentos."""
    try:
        return operation(*args)
    except ZeroDivisionError:
        print("No se puede dividr por cero")
        return None

if __name__ == "__main__":
    math_operation(add, 5, 3)
    math_operation(subtract, 10, 4)
    math_operation(multiply, 2, 6)
    math_operation(divide, 15, 3)
    math_operation(divide, 10, 0)
    math_operation(add, 1, 2, 3, 4, 5)
    math_operation(multiply, 1, 2, 3, 4, 5)