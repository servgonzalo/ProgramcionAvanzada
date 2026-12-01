"""Clase Ambulatorio para gestionar los médicos del centro."""

from typing import List
from medico import Medico


class Ambulatorio:
    """Representa un centro de asistencia médica primaria."""

    def __init__(self, nombre: str) -> None:
        self._nombre: str = ""
        self.nombre = nombre
        self._medico: List[Medico] = []

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del ambulatorio."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del ambulatorio no puede estar vacío.")
        self._nombre = valor.strip()

    def anadir_medico(self, medico: Medico) -> None:
        """Añade un objeto Medico a la lista de médicos del ambulatorio."""
        if not isinstance(medico, Medico):
            raise TypeError("Solo se pueden añadir instancias de Medico.")
        self._medico.append(medico)

    def obtener_medico(self, i: int) -> Medico:
        """Devuelve el objeto Medico en la posición i."""
        return self._medico[i]

    def num_medicos(self) -> int:
        """Devuelve el número total de médicos del ambulatorio."""
        return len(self._medico)