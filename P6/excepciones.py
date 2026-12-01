"""Excepciones personalizadas para la gestión de citas médicas."""


class PeriodoCompletoError(Exception):
    """Se lanza cuando se intenta añadir una cita a un periodo sin plazas libres."""


class SinPacientesError(Exception):
    """Se lanza cuando se intenta atender al siguiente paciente en un periodo vacío."""