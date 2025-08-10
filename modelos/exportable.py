from abc import ABC, abstractmethod

class Exportable(ABC):
    @abstractmethod
    def resumen_texto(self) -> str:
        ...
