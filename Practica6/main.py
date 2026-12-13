import sys
import os

ruta_universidad = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ruta_universidad)
sys.path.append("..")

from paciente import Paciente, Infantil, Adulto
from medico import Medico
from citas import Citas
from ambulatorio import Ambulatorio
from excepciones import SinPacientesError, PeriodoCompletoError
from Funciones_Externas.utils import crear_menu, leer_cadena, leer_int, generar_id

def main():
    ambulatorio = Ambulatorio(leer_cadena("Nombre del Ambulatorio: "))
    opcion = 0

    menu: list[str] = [
        "Dar de alta a un medico",
        "Dar de alta paciente asignandolos a un medico",
        "Solicitar y asignar cita a un paciente en una franja disponible de su medico",
        "Atender la siguiente cia del medico en consulta",
        "Consultar el total de citas del dia y el estado de la consulta",
        "Terminar"
    ]

    while True:
        opcion = crear_menu(menu)

        if opcion == 1:
            identif = leer_cadena("Asigna un ID al Medico: ")
            if not identif.strip():
                identif = generar_id()
            nombre = leer_cadena("Nombre del Medico a dar de alta: ")
            horario = leer_cadena("Escribe el horario en este formato XX:XX-XX:XX: ")
            medico = Medico(identif, nombre, horario)
            ambulatorio.anadir_medico(medico)

        elif opcion == 2:
            sub_menu: list[str] = ["Adulto", "Infante"]
            tipo = crear_menu(sub_menu)

            identif = leer_cadena("Asigna un ID al Paciente: ")
            if not identif.strip():
                identif = generar_id()

            if tipo == 1:
                activo = leer_cadena("El paciente esta activo? Y/N: ")
                if activo.strip().upper() == "Y":
                    adulto_activo = True
                elif activo.strip().upper() == "N":
                    adulto_activo = False
                else:
                    adulto_activo = None
                paciente = Adulto(identif, adulto_activo)

            elif tipo == 2:
                edad = leer_int("Edad del paciente: ")
                sexo = leer_cadena("Sexo del paciente: ")
                paciente = Infantil(identif, edad, sexo)

            if ambulatorio.num_medicos() == 0:
                print("No hay medicos dados de alta. Crea uno primero:")
                id_med = leer_cadena("Asigna un ID al Medico: ")
                if not id_med.strip():
                    id_med = generar_id()
                nombre = leer_cadena("Nombre del Medico a dar de alta: ")
                horario = leer_cadena("Escribe el horario en este formato XX:XX-XX:XX: ")
                medico = Medico(id_med, nombre, horario)
                ambulatorio.anadir_medico(medico)
                medico.anadir_paciente(paciente)
            else:
                encontrado = False
                while not encontrado:
                    buscar = leer_cadena("Identificador del medico al cual asignar al paciente: ")
                    for i in range(ambulatorio.num_medicos()):
                        m = ambulatorio.obtener_medico(i)
                        if m.identif == buscar:
                            m.anadir_paciente(paciente)
                            encontrado = True
                            break
                    if not encontrado:
                        print(f"No hay ningun medico con el identificador: {buscar}")

        elif opcion == 3: #Estoy asumiendo que ya se ha pasado por opcion 1 y 2
            if ambulatorio.num_medicos() == 0:
                print("No hay medicos dados de alta.")
            else:
                franja = leer_cadena("Escribe la hora de la cita en formato XX:XX (ej. 09:00): ")
                encontrado = False
                while not encontrado:
                    buscar_med = leer_cadena("Identificador del medico del paciente: ")
                    for i in range(ambulatorio.num_medicos()):
                        medico = ambulatorio.obtener_medico(i)

                        if medico.identif == buscar_med:
                            encontrado = True
                            buscar_pac = leer_cadena("Identificador del paciente: ")
                            if medico.anadir_cita_paciente(franja, buscar_pac):
                                print("Cita asignada correctamente.")
                            else:
                                print("No se pudo asignar la cita (paciente no registrado o franja completa/no valida).")
                            break

                    if not encontrado:
                        print(f"No hay ningun medico con el identificador: {buscar_med}")

        elif opcion == 4:
            if ambulatorio.num_medicos() == 0:
                print("No hay medicos dados de alta.")
            else:
                encontrado = False
                while not encontrado:
                    buscar_med = leer_cadena("Identificador del medico: ")
                    for i in range(ambulatorio.num_medicos()):
                        medico = ambulatorio.obtener_medico(i)

                        if buscar_med == medico.identif:
                            encontrado = True
                            print(medico.siguiente_cita())
                            break
                    if not encontrado:
                        print(f"No hay ningun medico con el identificador: {buscar_med}")

        elif opcion == 5:
            suma = 0
            print(f"Para {ambulatorio.nombre}:\n")
            for i in range(ambulatorio.num_medicos()):
                medico = ambulatorio.obtener_medico(i)

                suma += medico.total_pacientes_citados()
                print(f"Medico: {medico.nombre} | ID: {medico.identif} | Horario: {medico.horario}\nPacientes Citados: {medico.total_pacientes_citados()}\n==================================")
            print(f"Total de citas restantes del dia: {suma}")

        elif opcion == 6:
            print("Programa Terminado")
            break

def ejecutar_pruebas() -> None:
    """Ejecuta una batería de pruebas verificando las clases y métodos."""
    print("=== INICIANDO PRUEBAS DE LA PRÁCTICA 6 ===")

    # 1. Pruebas de la jerarquía de Pacientes
    adulto_activo = Adulto(identif="11111111A", en_activo=True)
    adulto_inactivo = Adulto(identif="22222222B", en_activo=False)
    infante_nino = Infantil(identif="33333333C", edad=8, sexo="masculino")
    infante_nina = Infantil(identif="44444444D", edad=5, sexo="femenino")

    assert adulto_activo.tipo() == "Es adulto"
    assert adulto_activo.esta_activo() is True
    assert adulto_inactivo.esta_activo() is False
    assert infante_nino.tipo() == "Es infantil"
    assert infante_nino.es_varon() is True
    assert infante_nina.es_varon() is False
    print(" Clases Paciente, Adulto e Infantil verificadas correctamente.")

    # 2. Pruebas de Citas y control de excepciones
    Citas.asignar_citas_por_periodo(2)  # Configurar capacidad a 2 para probar el límite
    cita_0900 = Citas("09:00")
    assert cita_0900.hora == "09:00"
    assert cita_0900.num_pacientes_citados() == 0

    cita_0900.anadir_paciente(adulto_activo)
    cita_0900.anadir_paciente(infante_nino)
    assert cita_0900.num_pacientes_citados() == 2

    # Verificar PeriodoCompletoError
    try:
        cita_0900.anadir_paciente(infante_nina)
        assert False, "Debería haber lanzado PeriodoCompletoError"
    except PeriodoCompletoError:
        print(" Excepción PeriodoCompletoError capturada y verificada.")

    # Verificar atención FIFO
    atendido1 = cita_0900.siguiente_paciente()
    assert atendido1.identif == "11111111A"
    assert cita_0900.num_pacientes_citados() == 1

    atendido2 = cita_0900.siguiente_paciente()
    assert atendido2.identif == "33333333C"
    assert cita_0900.num_pacientes_citados() == 0

    # Verificar SinPacientesError
    try:
        cita_0900.siguiente_paciente()
        assert False, "Debería haber lanzado SinPacientesError"
    except SinPacientesError:
        print(" Excepción SinPacientesError capturada y verificada.")

    # 3. Pruebas de Ambulatorio y Medico
    centro = Ambulatorio("Centro de Salud La Alamedilla")
    assert centro.nombre == "Centro de Salud La Alamedilla"

    dr_perez = Medico("MED001", "Dr. Pérez", "09:00-15:00")
    dr_gomez = Medico("MED002", "Dra. Gómez", "15:00-21:00")
    centro.anadir_medico(dr_perez)
    centro.anadir_medico(dr_gomez)

    assert centro.num_medicos() == 2
    assert centro.obtener_medico(0).identif == "MED001"
    assert centro.obtener_medico(1).nombre == "Dra. Gómez"
    print(" Clase Ambulatorio y adición de médicos verificada.")

    # 4. Asignación de pacientes al médico
    dr_perez.anadir_paciente(adulto_activo)
    dr_perez.anadir_paciente(infante_nino)
    assert dr_perez.num_pacientes() == 2
    assert dr_perez.obtener_paciente("11111111A") is not None
    assert dr_perez.obtener_paciente("99999999Z") is None
    print(" Asignación y consulta de pacientes del médico verificada.")

    # 5. Citaciones con el médico
    # Paciente no dado de alta -> debe fallar (False)
    assert dr_perez.anadir_cita_paciente("09:00", "44444444D") is False

    # Pacientes dados de alta
    assert dr_perez.anadir_cita_paciente("09:00", "11111111A") is True
    assert dr_perez.anadir_cita_paciente("09:00", "33333333C") is True

    # Periodo completo (límite establecido en 2) -> debe fallar (False)
    paciente_extra = Adulto("55555555E", en_activo=True)
    dr_perez.anadir_paciente(paciente_extra)
    assert dr_perez.anadir_cita_paciente("09:00", "55555555E") is False

    # Citarlo a las 09:30 sí debe funcionar
    assert dr_perez.anadir_cita_paciente("09:30", "55555555E") is True
    assert dr_perez.total_pacientes_citados() == 3
    print(" Adición de citas y control de cupo en Medico verificados.")

    # 6. Flujo de atención de citas (cronológico y FIFO)
    msg1 = dr_perez.siguiente_cita()
    assert "11111111A" in msg1
    print(f" -> {msg1}")

    msg2 = dr_perez.siguiente_cita()
    assert "33333333C" in msg2
    print(f" -> {msg2}")

    msg3 = dr_perez.siguiente_cita()
    assert "55555555E" in msg3 and "09:30" in msg3
    print(f" -> {msg3}")

    msg_fin = dr_perez.siguiente_cita()
    assert msg_fin == "No existen más citas pendientes para este médico."
    print(f" -> {msg_fin}")

    assert dr_perez.total_pacientes_citados() == 0
    print(" Orden de atención cronológica y vaciado de citas verificado.")

    print("\n=== TODAS LAS PRUEBAS SE SUPERARON EXITOSAMENTE! ===")


            


if __name__ == "__main__":
    ejecutar_pruebas()
    main()