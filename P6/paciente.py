"""Jerarquía de clases para los pacientes del ambulatorio."""

from abc import ABC, abstractmethod


class Paciente(ABC):
    """Clase abstracta base para representar a un paciente."""

    def __init__(self, identif: str) -> None:
        if not isinstance(identif, str) or not identif.strip():
            raise ValueError("El identificador del paciente debe ser una cadena no vacía.")
        self._identif: str = identif.strip()

    @property
    def identif(self) -> str:
        """Devuelve el identificador único del paciente."""
        return self._identif

    @abstractmethod
    def tipo(self) -> str:
        """Devuelve una cadena indicando el tipo de paciente."""


class Adulto(Paciente):
    """Representa a un paciente adulto del ambulatorio."""

    def __init__(self, identif: str, en_activo: bool = True) -> None:
        super().__init__(identif)
        if not isinstance(en_activo, bool):
            raise TypeError("El atributo en_activo debe ser booleano.")
        self._en_activo: bool = en_activo

    def tipo(self) -> str:
        """Devuelve el tipo de paciente adulto."""
        return "Es adulto"

    def esta_activo(self) -> bool:
        """Indica si el paciente adulto se encuentra laboralmente activo."""
        return self._en_activo


class Infantil(Paciente):
    """Representa a un paciente infantil del ambulatorio."""

    def __init__(self, identif: str, edad: int, sexo: str = "no especificado") -> None:
        super().__init__(identif)
        if type(edad) is not int or edad < 0:
            raise ValueError("La edad del paciente infantil debe ser un entero >= 0.")
        if not isinstance(sexo, str) or not sexo.strip():
            raise ValueError("El sexo debe ser una cadena de texto válida.")
        self._edad: int = edad
        self._sexo: str = sexo.strip().lower()

    def tipo(self) -> str:
        """Devuelve el tipo de paciente infantil."""
        return "Es infantil"

    def es_varon(self) -> bool:
        """Devuelve True si el sexo es masculino, False en caso contrario."""
        return self._sexo == "masculino"