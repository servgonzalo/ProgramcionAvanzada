"""Gestión de citas de un periodo individual de 30 minutos."""

from typing import Dict
from paciente import Paciente
from excepciones import PeriodoCompletoError, SinPacientesError


class Citas:
    """Representa las citas correspondientes a un único periodo de 30 minutos."""

    citas_por_periodo: int = 5

    def __init__(self, hora: str) -> None:
        self._hora: str = hora
        self._pacientes_citados: Dict[str, Paciente] = {}

    @property
    def hora(self) -> str:
        """Devuelve la hora correspondiente al periodo."""
        return self._hora

    def anadir_paciente(self, paciente: Paciente) -> None:
        """Añade un paciente al periodo si hay plazas disponibles."""
        if len(self._pacientes_citados) >= self.citas_por_periodo:
            raise PeriodoCompletoError(f"El periodo de las {self._hora} está completo.")
        if paciente.identif in self._pacientes_citados:
            raise ValueError("El paciente ya tiene cita en este periodo.")
        self._pacientes_citados[paciente.identif] = paciente

    def siguiente_paciente(self) -> Paciente:
        """Atiende al siguiente paciente en orden FIFO y lo elimina del periodo."""
        if not self._pacientes_citados:
            raise SinPacientesError(f"No hay pacientes citados a las {self._hora}.")
        primer_id = next(iter(self._pacientes_citados))
        return self._pacientes_citados.pop(primer_id)

    def num_pacientes_citados(self) -> int:
        """Devuelve el número de pacientes citados en este periodo."""
        return len(self._pacientes_citados)

    @classmethod
    def asignar_citas_por_periodo(cls, n: int) -> None:
        """Establece el número máximo de pacientes por periodo."""
        if type(n) is not int or n <= 0:
            raise ValueError("El número de citas por periodo debe ser un entero positivo.")
        cls.citas_por_periodo = n