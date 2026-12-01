"""Gestión de médicos, sus pacientes asignados y periodos de cita."""

from typing import Dict, List, Optional
from paciente import Paciente
from citas import Citas
from excepciones import PeriodoCompletoError, SinPacientesError


class Medico:
    """Representa a un médico del ambulatorio."""

    hora_periodo: List[str] = []

    def __init__(self, identif: str, nombre: str, horario: str) -> None:
        self._identif: str = identif
        self._nombre: str = nombre
        self._horario: str = ""
        self._pacientes: Dict[str, Paciente] = {}
        self._periodos: List[Citas] = []
        self.horario = horario  # Invoca el setter para validar y generar periodos

    @property
    def identif(self) -> str:
        """Devuelve el identificador del médico."""
        return self._identif

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del médico."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del médico no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def horario(self) -> str:
        """Devuelve el horario de consulta del médico (hh:mm-hh:mm)."""
        return self._horario

    @horario.setter
    def horario(self, valor: str) -> None:
        """Valida el horario 'hh:mm-hh:mm' y genera los tramos de 30 minutos."""
        try:
            inicio_str, fin_str = valor.strip().split("-")
            h_ini, m_ini = map(int, inicio_str.split(":"))
            h_fin, m_fin = map(int, fin_str.split(":"))
            min_inicio = h_ini * 60 + m_ini
            min_fin = h_fin * 60 + m_fin
            if min_fin <= min_inicio:
                raise ValueError("La hora de fin debe ser posterior a la de inicio.")
        except ValueError as err:
            raise ValueError("Formato de horario inválido. Use 'hh:mm-hh:mm'.") from err

        self._horario = valor.strip()
        self._periodos.clear()
        horas_generadas: List[str] = []

        for minutos in range(min_inicio, min_fin, 30):
            hh = minutos // 60
            mm = minutos % 60
            hora_str = f"{hh:02d}:{mm:02d}"
            horas_generadas.append(hora_str)
            self._periodos.append(Citas(hora_str))

        Medico.hora_periodo = horas_generadas

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Añade un paciente al diccionario de pacientes asignados al médico."""
        self._pacientes[paciente.identif] = paciente

    def obtener_paciente(self, id_paciente: str) -> Optional[Paciente]:
        """Devuelve el paciente asignado cuyo ID coincida, o None si no existe."""
        return self._pacientes.get(id_paciente)

    def anadir_cita_paciente(self, hora: str, id_paciente: str) -> bool:
        """Asigna una cita en la hora indicada si el paciente existe y hay cupo."""
        paciente = self.obtener_paciente(id_paciente)
        if paciente is None:
            return False

        for periodo in self._periodos:
            if periodo.hora == hora:
                try:
                    periodo.anadir_paciente(paciente)
                    return True
                except (PeriodoCompletoError, ValueError):
                    return False
        return False

    def siguiente_cita(self) -> str:
        """Atiende al siguiente paciente en orden cronológico y FIFO."""
        for periodo in self._periodos:
            if periodo.num_pacientes_citados() > 0:
                try:
                    paciente = periodo.siguiente_paciente()
                    return (
                        f"Atendido paciente {paciente.identif} ({paciente.tipo()}) "
                        f"en el periodo de las {periodo.hora}."
                    )
                except SinPacientesError:
                    continue
        return "No existen más citas pendientes para este médico."

    def num_periodos(self) -> int:
        """Devuelve el número total de periodos diarios del médico."""
        return len(self._periodos)

    def num_pacientes(self) -> int:
        """Devuelve el número total de pacientes asignados al médico."""
        return len(self._pacientes)

    def total_pacientes_citados(self) -> int:
        """Suma los pacientes citados en todos los periodos del día actual."""
        return sum(p.num_pacientes_citados() for p in self._periodos)