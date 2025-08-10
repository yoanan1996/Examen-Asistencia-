from abc import ABC, abstractmethod
from datetime import date

class RegistroAsistencia(ABC):
    def __init__(self, alumno_id: int, fecha: date) -> None:
        self.alumno_id = alumno_id
        self.fecha = fecha

    @abstractmethod
    def validar(self) -> bool:
        ...
