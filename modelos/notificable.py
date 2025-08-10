from abc import ABC, abstractmethod

class Notificable(ABC):
    @abstractmethod
    def generar_mensaje(self, nombre_alumno: str) -> str:
        ...
