"""Script principal de la Práctica 6: Gestión de Ambulatorio."""

from ambulatorio import Ambulatorio
from medico import Medico
from citas import Citas
from paciente import Adulto, Infantil
from excepciones import PeriodoCompletoError, SinPacientesError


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
    print("\n=== TODAS LAS PRUEBAS SE SUPERARON EXITOSAMENTE! ===\n")


def seleccionar_medico(ambulatorio: Ambulatorio) -> Medico | None:
    """Muestra los médicos disponibles y devuelve el seleccionado."""
    if ambulatorio.num_medicos() == 0:
        print("No hay médicos registrados en el ambulatorio.")
        return None
    for idx in range(ambulatorio.num_medicos()):
        med = ambulatorio.obtener_medico(idx)
        print(f"{idx}. {med.nombre} (ID: {med.identif}, Horario: {med.horario})")
    try:
        indice = int(input("Seleccione el índice del médico: "))
        return ambulatorio.obtener_medico(indice)
    except (ValueError, IndexError):
        print("Selección de médico no válida.")
        return None


def main() -> None:
    """Menú interactivo para gestionar el ambulatorio."""
    # Ejecutamos primero las pruebas automáticas y restauramos el cupo por defecto
    ejecutar_pruebas()
    Citas.asignar_citas_por_periodo(5)

    ambulatorio = Ambulatorio("Ambulatorio Universidad de Alcalá")

    while True:
        print(f"\n=== GESTIÓN DEL {ambulatorio.nombre.upper()} ===")
        print("1. Dar de alta médico en el ambulatorio")
        print("2. Dar de alta paciente (Adulto o Infantil) y asignarlo a un médico")
        print("3. Solicitar y asignar cita a un paciente")
        print("4. Atender siguiente cita de un médico")
        print("5. Consultar total de citas del día y estado de consulta")
        print("6. Salir")

        opcion = input("Elija una opción (1-6): ").strip()

        if opcion == "1":
            try:
                id_med = input("Identificador del médico: ").strip()
                nombre = input("Nombre del médico: ").strip()
                horario = input("Horario (ej. 09:00-15:00): ").strip()
                medico = Medico(id_med, nombre, horario)
                ambulatorio.anadir_medico(medico)
                print(f"Médico {nombre} añadido con {medico.num_periodos()} periodos diarios.")
            except ValueError as e:
                print(f"Error al crear médico: {e}")

        elif opcion == "2":
            medico = seleccionar_medico(ambulatorio)
            if not medico:
                continue
            tipo_p = input("Tipo de paciente (1: Adulto, 2: Infantil): ").strip()
            id_pac = input("Identificador del paciente: ").strip()
            try:
                if tipo_p == "1":
                    activo = input("¿Está en activo? (s/n): ").strip().lower() == "s"
                    paciente = Adulto(id_pac, activo)
                elif tipo_p == "2":
                    edad = int(input("Edad del menor: "))
                    sexo = input("Sexo (masculino/femenino/no especificado): ").strip()
                    paciente = Infantil(id_pac, edad, sexo)
                else:
                    print("Tipo de paciente no válido.")
                    continue
                medico.anadir_paciente(paciente)
                print(f"Paciente {id_pac} ({paciente.tipo()}) asignado a {medico.nombre}.")
            except ValueError as e:
                print(f"Error en los datos del paciente: {e}")

        elif opcion == "3":
            medico = seleccionar_medico(ambulatorio)
            if not medico:
                continue
            id_pac = input("Identificador del paciente: ").strip()
            print("Franjas disponibles:")
            for p in medico._periodos:
                libres = Citas.citas_por_periodo - p.num_pacientes_citados()
                if libres > 0:
                    print(f"  - {p.hora} ({libres} plazas libres)")
            hora = input("Introduzca la hora elegida (ej. 09:00): ").strip()
            if medico.anadir_cita_paciente(hora, id_pac):
                print("Cita asignada correctamente.")
            else:
                print("No se pudo asignar la cita (verifique que el paciente exista y haya plazas).")

        elif opcion == "4":
            medico = seleccionar_medico(ambulatorio)
            if medico:
                print(medico.siguiente_cita())

        elif opcion == "5":
            medico = seleccionar_medico(ambulatorio)
            if medico:
                print(f"\nEstado de consulta - {medico.nombre} ({medico.horario}):")
                print(f"Pacientes asignados: {medico.num_pacientes()}")
                print(f"Total de citas pendientes hoy: {medico.total_pacientes_citados()}")
                for p in medico._periodos:
                    print(f"  [{p.hora}] -> {p.num_pacientes_citados()}/{Citas.citas_por_periodo} citados")

        elif opcion == "6":
            print("Saliendo del sistema.")
            break
        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    main()